import os
from datetime import datetime, timezone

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


class DuplicateAccountError(Exception):
    pass


def register_user(email, password_hash, is_admin=False):
    try:
        return create_user(email, password_hash, is_admin)
    except DuplicateKeyError as exc:
        raise DuplicateAccountError from exc
