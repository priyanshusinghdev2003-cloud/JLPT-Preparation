import os
from datetime import date, datetime, timedelta, timezone

from bson import ObjectId
from pymongo import MongoClient, ReturnDocument
from pymongo.errors import DuplicateKeyError


_client = None
_database = None


def get_database():
    global _client, _database
    uri = os.environ.get("MONGODB_URI")
    if not uri:
        raise RuntimeError("MongoDB is not configured. Set MONGODB_URI to enable accounts and AI features.")
    if _database is None:
        _client = MongoClient(uri, serverSelectionTimeoutMS=3000)
        _database = _client[os.environ.get("MONGODB_DATABASE", "jlpt_preparation")]
        _database.users.create_index("email", unique=True)
        _database.speaking_ai_usage.create_index(
            [("user_id", 1), ("date", 1)],
            unique=True
        )
        for collection_name in ("private_vocabulary", "private_kanji"):
            _database[collection_name].create_index(
                [("user_id", 1), ("level_code", 1), ("created_at", -1)]
            )
        _database.favorite_vocabulary.create_index(
            [("user_id", 1), ("created_at", -1)]
        )
        _database.reading_assessments.create_index("expires_at", expireAfterSeconds=0)
        _database.practice_streak_weeks.create_index(
            [("user_id", 1), ("activity", 1), ("week_start", 1)],
            unique=True
        )
    return _database


def serialize_user(user):
    if not user:
        return None
    return {
        "id": str(user["_id"]),
        "email": user["email"],
        "is_pro": bool(user.get("is_pro", False)),
        "is_admin": bool(user.get("is_admin", False)),
        "created_at": user["created_at"].isoformat()
    }


def create_user(email, password_hash, is_admin=False):
    users = get_database().users
    user = {
        "email": email,
        "password_hash": password_hash,
        "is_pro": False,
        "is_admin": is_admin,
        "created_at": datetime.now(timezone.utc)
    }
    result = users.insert_one(user)
    user["_id"] = result.inserted_id
    return serialize_user(user)


def get_user_by_email(email):
    return get_database().users.find_one({"email": email})


def get_user_by_id(user_id):
    if not ObjectId.is_valid(user_id):
        return None
    return get_database().users.find_one({"_id": ObjectId(user_id)})


def list_users():
    return [
        serialize_user(user)
        for user in get_database().users.find(
            {},
            {"email": 1, "is_pro": 1, "is_admin": 1, "created_at": 1}
        ).sort("created_at", 1)
    ]


def set_pro_status(user_id, is_pro):
    if not ObjectId.is_valid(user_id):
        return None
    user = get_database().users.find_one_and_update(
        {"_id": ObjectId(user_id)},
        {"$set": {"is_pro": is_pro}},
        return_document=ReturnDocument.AFTER,
        projection={"email": 1, "is_pro": 1, "is_admin": 1, "created_at": 1}
    )
    return serialize_user(user)


def reserve_speaking_refresh(user_id):
    usage = get_database().speaking_ai_usage
    today = datetime.now(timezone.utc).date().isoformat()
    try:
        record = usage.find_one_and_update(
            {"user_id": user_id, "date": today, "count": {"$lt": 1}},
            {"$inc": {"count": 1}},
            upsert=True,
            return_document=ReturnDocument.AFTER
        )
        return record is not None and record.get("count") == 1
    except DuplicateKeyError:
        return False


def release_speaking_refresh(user_id):
    today = datetime.now(timezone.utc).date().isoformat()
    get_database().speaking_ai_usage.update_one(
        {"user_id": user_id, "date": today, "count": {"$gt": 0}},
        {"$inc": {"count": -1}}
    )


def get_today_speaking_refresh(user_id):
    today = datetime.now(timezone.utc).date().isoformat()
    return get_database().speaking_ai_usage.find_one(
        {"user_id": user_id, "date": today, "count": {"$gt": 0}},
        {"_id": 0, "lesson_id": 1, "level": 1, "data": 1}
    )


def save_speaking_refresh(user_id, lesson_id, level, generated_data):
    today = datetime.now(timezone.utc).date().isoformat()
    result = get_database().speaking_ai_usage.update_one(
        {"user_id": user_id, "date": today, "count": 1},
        {"$set": {"lesson_id": lesson_id, "level": level, "data": generated_data}}
    )
    if result.matched_count != 1:
        raise RuntimeError("Could not save the speaking refresh for today.")


def create_reading_assessment(user_id, level, assessment, timer_seconds):
    now = datetime.now(timezone.utc)
    document = {
        "user_id": user_id,
        "level": level,
        "title": assessment["title"],
        "passage": assessment["passage"],
        "questions": assessment["questions"],
        "timer_seconds": timer_seconds,
        "created_at": now,
        "expires_at": now + timedelta(hours=2),
        "started_at": None,
        "submitted": False
    }
    result = get_database().reading_assessments.insert_one(document)
    return str(result.inserted_id)


def start_reading_assessment(user_id, assessment_id):
    if not ObjectId.is_valid(assessment_id):
        return None
    now = datetime.now(timezone.utc)
    return get_database().reading_assessments.find_one_and_update(
        {
            "_id": ObjectId(assessment_id),
            "user_id": user_id,
            "started_at": None,
            "submitted": False,
            "expires_at": {"$gt": now}
        },
        {"$set": {"started_at": now}},
        return_document=ReturnDocument.AFTER,
        projection={"timer_seconds": 1, "started_at": 1}
    )


def consume_reading_assessment(user_id, assessment_id):
    if not ObjectId.is_valid(assessment_id):
        return None
    now = datetime.now(timezone.utc)
    return get_database().reading_assessments.find_one_and_update(
        {
            "_id": ObjectId(assessment_id),
            "user_id": user_id,
            "started_at": {"$ne": None},
            "submitted": False,
            "expires_at": {"$gt": now}
        },
        {"$set": {"submitted": True, "submitted_at": now}},
        return_document=ReturnDocument.BEFORE
    )


def record_practice_activity(user_id, activity, activity_date):
    if activity not in ("reading", "speaking"):
        raise ValueError("Unsupported practice activity.")
    if not isinstance(activity_date, date):
        raise ValueError("A valid activity date is required.")

    week_start = activity_date - timedelta(days=activity_date.weekday())
    collection = get_database().practice_streak_weeks
    query = {
        "user_id": user_id,
        "activity": activity,
        "week_start": week_start.isoformat()
    }
    now = datetime.now(timezone.utc)
    collection.update_one(
        query,
        {
            "$addToSet": {"days_completed": activity_date.weekday()},
            "$setOnInsert": {"created_at": now, "week_complete": False},
            "$set": {"updated_at": now}
        },
        upsert=True
    )
    week = collection.find_one(query, {"days_completed": 1})
    if week and len(week.get("days_completed", [])) == 7:
        collection.update_one(query, {"$set": {"week_complete": True}})
    return get_practice_streak(user_id, activity, activity_date)


def get_practice_streak(user_id, activity, activity_date):
    if activity not in ("reading", "speaking"):
        raise ValueError("Unsupported practice activity.")
    if not isinstance(activity_date, date):
        raise ValueError("A valid activity date is required.")

    week_start = activity_date - timedelta(days=activity_date.weekday())
    collection = get_database().practice_streak_weeks
    query = {"user_id": user_id, "activity": activity}
    current_week = collection.find_one(
        {**query, "week_start": week_start.isoformat()},
        {"days_completed": 1, "week_complete": 1}
    ) or {}
    completed_weeks = {
        item["week_start"]
        for item in collection.find(
            {**query, "week_complete": True, "week_start": {"$lte": week_start.isoformat()}},
            {"week_start": 1}
        )
    }
    streak_week = week_start if current_week.get("week_complete") else week_start - timedelta(days=7)
    streak_weeks = 0
    while streak_week.isoformat() in completed_weeks:
        streak_weeks += 1
        streak_week -= timedelta(days=7)

    days_completed = sorted(set(current_week.get("days_completed", [])))
    return {
        "activity": activity,
        "week_start": week_start.isoformat(),
        "days_completed": days_completed,
        "week_complete": bool(current_week.get("week_complete")),
        "streak_weeks": streak_weeks
    }


def _private_collection(kind):
    collection_names = {
        "vocab": "private_vocabulary",
        "kanji": "private_kanji"
    }
    if kind not in collection_names:
        raise ValueError("Unsupported private study item type.")
    return get_database()[collection_names[kind]]


def _serialize_private_item(document):
    item = {
        key: value
        for key, value in document.items()
        if key not in ("_id", "user_id", "created_at")
    }
    item["id"] = f"private-{document['_id']}"
    item["is_private"] = True
    return item


def add_private_study_item(user_id, kind, level_code, data):
    collection = _private_collection(kind)
    item = {
        "user_id": user_id,
        "level_code": level_code,
        "created_at": datetime.now(timezone.utc),
        **data
    }
    result = collection.insert_one(item)
    item["_id"] = result.inserted_id
    return _serialize_private_item(item)


def get_private_study_items(user_id, kind, level_code=None):
    query = {"user_id": user_id}
    if level_code:
        query["level_code"] = level_code.upper()
    documents = _private_collection(kind).find(query).sort("created_at", -1)
    return [_serialize_private_item(item) for item in documents]


def delete_private_study_item(user_id, kind, item_id):
    prefix = "private-"
    if not item_id.startswith(prefix):
        return False
    object_id = item_id[len(prefix):]
    if not ObjectId.is_valid(object_id):
        return False
    result = _private_collection(kind).delete_one({
        "_id": ObjectId(object_id),
        "user_id": user_id
    })
    return result.deleted_count == 1


def _serialize_favorite_vocabulary(document):
    item = {
        key: value
        for key, value in document.items()
        if key not in ("_id", "user_id", "created_at")
    }
    item["id"] = f"favorite-{document['_id']}"
    return item


def add_favorite_vocabulary(user_id, data):
    item = {
        "user_id": user_id,
        "created_at": datetime.now(timezone.utc),
        **data
    }
    result = get_database().favorite_vocabulary.insert_one(item)
    item["_id"] = result.inserted_id
    return _serialize_favorite_vocabulary(item)


def get_favorite_vocabulary(user_id):
    documents = get_database().favorite_vocabulary.find(
        {"user_id": user_id}
    ).sort("created_at", -1)
    return [_serialize_favorite_vocabulary(item) for item in documents]


def delete_favorite_vocabulary(user_id, item_id):
    prefix = "favorite-"
    if not item_id.startswith(prefix):
        return False
    object_id = item_id[len(prefix):]
    if not ObjectId.is_valid(object_id):
        return False
    result = get_database().favorite_vocabulary.delete_one({
        "_id": ObjectId(object_id),
        "user_id": user_id
    })
    return result.deleted_count == 1


class DuplicateAccountError(Exception):
    pass


def register_user(email, password_hash, is_admin=False):
    try:
        return create_user(email, password_hash, is_admin)
    except DuplicateKeyError as exc:
        raise DuplicateAccountError from exc
