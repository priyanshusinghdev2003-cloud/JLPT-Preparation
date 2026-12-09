import os
import re
import secrets
import unicodedata
from datetime import date, datetime, timedelta, timezone
from flask import Flask, render_template, request, jsonify, session, redirect
from dotenv import load_dotenv
from pymongo.errors import PyMongoError
from werkzeug.security import check_password_hash, generate_password_hash
import account_store
import ai_service
import database as db
import youtube_service

load_dotenv(os.path.join(os.path.dirname(__file__), ".env"))

app = Flask(__name__)
app.secret_key = os.environ.get("FLASK_SECRET_KEY") or secrets.token_hex(32)
app.config.update(
    SESSION_COOKIE_HTTPONLY=True,
    SESSION_COOKIE_SAMESITE="Lax"
)

# Ensure database is created and seeded
db.init_db()

# --- Utility for Text Similarity and Japanese Normalization ---
def normalize_japanese(text):
    if not text:
        return ""
    # Normalize unicode (NFKC)
    text = unicodedata.normalize('NFKC', text)
    # Remove Japanese and standard punctuation, symbols, whitespace
    text = re.sub(r'[\s\u3000\u3001\u3002、。！？!?・「」『』（）()\.,\-–—]+', '', text)
    return text.lower()

def calculate_similarity(target, spoken):
    t_clean = normalize_japanese(target)
    s_clean = normalize_japanese(spoken)

    if not t_clean:
        return 100.0, "Empty target text"
    if not s_clean:
        return 0.0, "No speech detected"

    # Levenshtein distance calculation
    len_t = len(t_clean)
    len_s = len(s_clean)
    dp = [[0] * (len_s + 1) for _ in range(len_t + 1)]

    for i in range(len_t + 1):
        dp[i][0] = i
    for j in range(len_s + 1):
        dp[0][j] = j

    for i in range(1, len_t + 1):
        for j in range(1, len_s + 1):
            cost = 0 if t_clean[i - 1] == s_clean[j - 1] else 1
            dp[i][j] = min(
                dp[i - 1][j] + 1,      # deletion
                dp[i][j - 1] + 1,      # insertion
                dp[i - 1][j - 1] + cost # substitution
            )

    dist = dp[len_t][len_s]
    max_len = max(len_t, len_s)
    similarity = max(0.0, (1.0 - (dist / max_len)) * 100.0)
    return round(similarity, 1), dist

# --- Frontend Routes ---
@app.route("/")
def index():
    try:
        user = _session_user()
    except (RuntimeError, PyMongoError):
        app.logger.exception("Could not verify the current account session.")
        return render_template(
            "landing.html",
            auth_error="Account services are temporarily unavailable. Please try again shortly."
        ), 503
    if not user:
        return render_template("landing.html")
    return render_template("index.html")


@app.route("/admin")
def admin_dashboard():
    try:
        user = _session_user()
    except (RuntimeError, PyMongoError):
        app.logger.exception("Could not verify the current account session.")
        return render_template(
            "landing.html",
            auth_error="Account services are temporarily unavailable. Please try again shortly."
        ), 503
    if not user or not user.get("is_admin"):
        return redirect("/")
    return render_template("admin.html", admin_email=user["email"])


def _session_user():
    user_id = session.get("user_id")
    if not user_id:
        return None
    user = account_store.get_user_by_id(user_id)
    if not user:
        session.clear()
    else:
        configured_admin_email = os.environ.get("JLPT_ADMIN_EMAIL", "").strip().lower()
        user_email = user.get("email", "")
        if configured_admin_email and isinstance(user_email, str):
            user["is_admin"] = bool(
                user.get("is_admin") or user_email.strip().lower() == configured_admin_email
            )
    return user


def _can_use_pro_features(user):
    return bool(user and (user.get("is_pro") or user.get("is_admin")))


@app.route("/api/auth/me")
def auth_me():
    try:
        user = _session_user()
    except (RuntimeError, PyMongoError) as exc:
        return jsonify({"error": str(exc)}), 503
    return jsonify({
        "authenticated": bool(user),
        "user": account_store.serialize_user(user),
        "mongodb_configured": bool(os.environ.get("MONGODB_URI"))
    })


@app.route("/api/auth/register", methods=["POST"])
def register_account():
    data = request.get_json(silent=True) or {}
    if not isinstance(data, dict):
        return jsonify({"error": "A JSON object is required."}), 400
    email = str(data.get("email", "")).strip().lower()
    password = data.get("password", "")
    if not isinstance(password, str) or len(password) < 10:
        return jsonify({"error": "Password must be at least 10 characters."}), 400
    if len(email) > 254 or not re.fullmatch(r"[^@\s]+@[^@\s]+\.[^@\s]+", email):
        return jsonify({"error": "Enter a valid email address."}), 400
    admin_email = os.environ.get("JLPT_ADMIN_EMAIL", "").strip().lower()
    is_admin_email = bool(admin_email and email == admin_email)
    if is_admin_email:
        bootstrap_token = os.environ.get("JLPT_ADMIN_BOOTSTRAP_TOKEN", "")
        supplied_token = data.get("admin_token", "")
        if (
            not bootstrap_token
            or not isinstance(supplied_token, str)
            or not secrets.compare_digest(supplied_token, bootstrap_token)
        ):
            return jsonify({"error": "The configured administrator email requires its bootstrap token."}), 403
    try:
        user = account_store.register_user(
            email,
            generate_password_hash(password),
            is_admin=is_admin_email
        )
    except account_store.DuplicateAccountError:
        return jsonify({"error": "An account with that email already exists."}), 409
    except (RuntimeError, PyMongoError) as exc:
        return jsonify({"error": str(exc)}), 503
    session.clear()
    session["user_id"] = user["id"]
    return jsonify({"user": user}), 201


@app.route("/api/auth/login", methods=["POST"])
def login_account():
    data = request.get_json(silent=True) or {}
    if not isinstance(data, dict):
        return jsonify({"error": "A JSON object is required."}), 400
    email = str(data.get("email", "")).strip().lower()
    password = data.get("password", "")
    if not isinstance(password, str) or not email:
        return jsonify({"error": "Email and password are required."}), 400
    try:
        user = account_store.get_user_by_email(email)
    except (RuntimeError, PyMongoError) as exc:
        return jsonify({"error": str(exc)}), 503
    if not user or not check_password_hash(user["password_hash"], password):
        return jsonify({"error": "Email or password is incorrect."}), 401
    session.clear()
    session["user_id"] = str(user["_id"])
    return jsonify({"user": account_store.serialize_user(user)})


@app.route("/api/auth/logout", methods=["POST"])
def logout_account():
    session.clear()
    return jsonify({"success": True})


@app.route("/api/admin/users")
def admin_users():
    try:
        user = _session_user()
        if not user:
            return jsonify({"error": "Sign in to continue."}), 401
        if not user.get("is_admin"):
            return jsonify({"error": "Admin access is required."}), 403
        return jsonify(account_store.list_users())
    except (RuntimeError, PyMongoError) as exc:
        return jsonify({"error": str(exc)}), 503


@app.route("/api/admin/users/<user_id>/plan", methods=["PATCH"])
def admin_set_user_plan(user_id):
    try:
        user = _session_user()
        if not user:
            return jsonify({"error": "Sign in to continue."}), 401
        if not user.get("is_admin"):
            return jsonify({"error": "Admin access is required."}), 403
        data = request.get_json(silent=True) or {}
        if not isinstance(data, dict):
            return jsonify({"error": "A JSON object is required."}), 400
        if not isinstance(data.get("is_pro"), bool):
            return jsonify({"error": "is_pro must be a boolean."}), 400
        updated_user = account_store.set_pro_status(user_id, data["is_pro"])
        if not updated_user:
            return jsonify({"error": "Account not found."}), 404
        return jsonify(updated_user)
    except (RuntimeError, PyMongoError) as exc:
        return jsonify({"error": str(exc)}), 503


@app.route("/api/ai/generate", methods=["POST"])
def generate_ai_study_data():
    try:
        user = _session_user()
        if not user:
            return jsonify({"error": "Sign in to use AI assist.", "code": "login_required"}), 401
        if not _can_use_pro_features(user):
            return jsonify({
                "error": "AI assist is available to Pro accounts only.",
                "code": "pro_required"
            }), 403
        data = request.get_json(silent=True) or {}
        if not isinstance(data, dict):
            return jsonify({"error": "A JSON object is required."}), 400
        kind = data.get("type")
        if kind not in ("vocab", "kanji", "grammar"):
            return jsonify({"error": "Choose vocabulary, kanji, or grammar."}), 400
        try:
            result = ai_service.generate_study_data(kind, data)
        except ValueError as exc:
            return jsonify({"error": str(exc)}), 400
        except ai_service.AIServiceError as exc:
            return jsonify({"error": str(exc)}), 502

        return jsonify({"data": result})
    except (RuntimeError, PyMongoError) as exc:
        return jsonify({"error": str(exc)}), 503


@app.route("/api/ai/add-item", methods=["POST"])
def add_ai_study_item():
    try:
        user = _session_user()
        if not user:
            return jsonify({"error": "Sign in to add a private AI item.", "code": "login_required"}), 401
        if not _can_use_pro_features(user):
            return jsonify({
                "error": "AI item generation is available to Pro accounts only.",
                "code": "pro_required"
            }), 403
        data = request.get_json(silent=True) or {}
        if not isinstance(data, dict):
            return jsonify({"error": "A JSON object is required."}), 400
        kind = data.get("type")
        level_code = data.get("level")
        term = data.get("term")
        if kind not in ("vocab", "kanji"):
            return jsonify({"error": "AI Add supports vocabulary or kanji."}), 400
        if not isinstance(level_code, str) or not isinstance(term, str) or not term.strip():
            return jsonify({"error": "A level and vocabulary word or kanji are required."}), 400
        level = db.get_level_by_code(level_code.strip())
        if not level:
            return jsonify({"error": f"Level {level_code} not found."}), 404
        generation_input = {
            "type": kind,
            "level": level["code"],
            "word" if kind == "vocab" else "character": term.strip()
        }
        try:
            generated = ai_service.generate_study_data(kind, generation_input)
        except ValueError as exc:
            return jsonify({"error": str(exc)}), 400
        except ai_service.AIServiceError as exc:
            return jsonify({"error": str(exc)}), 502

        item = account_store.add_private_study_item(
            str(user["_id"]), kind, level["code"], generated
        )
        return jsonify({"item": item}), 201
    except (RuntimeError, PyMongoError) as exc:
        return jsonify({"error": str(exc)}), 503


@app.route("/api/ai/speaking-refresh", methods=["GET", "POST"])
def speaking_ai_refresh():
    try:
        user = _session_user()
        if not user:
            return jsonify({"error": "Sign in to use AI assist.", "code": "login_required"}), 401
        if not _can_use_pro_features(user):
            return jsonify({
                "error": "AI assist is available to Pro accounts only.",
                "code": "pro_required"
            }), 403
        user_id = str(user["_id"])

        if request.method == "GET":
            saved = account_store.get_today_speaking_refresh(user_id)
            lesson_id = request.args.get("lesson_id", type=int)
            level_code = request.args.get("level", "").upper()
            matches_lesson = bool(
                saved
                and saved.get("lesson_id") == lesson_id
                and saved.get("level") == level_code
            )
            saved_data = saved.get("data") if matches_lesson else None
            has_furigana = isinstance(saved_data, dict) and bool(saved_data.get("furigana"))
            return jsonify({
                "data": saved_data if has_furigana else None,
                "used_today": bool(saved) and not (matches_lesson and not has_furigana)
            })

        data = request.get_json(silent=True) or {}
        if not isinstance(data, dict):
            return jsonify({"error": "A JSON object is required."}), 400
        level_code = data.get("level")
        lesson_id = data.get("lesson_id")
        if (
            not isinstance(level_code, str)
            or not isinstance(lesson_id, int)
            or isinstance(lesson_id, bool)
            or lesson_id < 1
        ):
            return jsonify({"error": "A valid level and speaking lesson are required."}), 400
        level_code = level_code.strip().upper()
        lesson = next(
            (item for item in db.get_speaking_lessons(level_code) if item["id"] == lesson_id),
            None
        )
        if not lesson:
            return jsonify({"error": "Speaking lesson not found for this level."}), 404

        saved = account_store.get_today_speaking_refresh(user_id)
        upgrade_legacy_refresh = False
        if saved:
            if saved.get("lesson_id") == lesson_id and saved.get("level") == level_code:
                saved_data = saved.get("data")
                if isinstance(saved_data, dict) and saved_data.get("furigana"):
                    return jsonify({"data": saved_data, "used_today": True})
                upgrade_legacy_refresh = True
            else:
                return jsonify({
                    "error": "Your speaking paragraph refresh is used for today. Try again tomorrow.",
                    "code": "daily_limit_reached"
                }), 429
        reserved_refresh = False
        if not upgrade_legacy_refresh:
            reserved_refresh = account_store.reserve_speaking_refresh(user_id)
        if not upgrade_legacy_refresh and not reserved_refresh:
            return jsonify({
                "error": "Your speaking paragraph refresh is used for today. Try again tomorrow.",
                "code": "daily_limit_reached"
            }), 429
        try:
            generated = ai_service.generate_study_data("speaking", {
                "level": level_code,
                "title": lesson["title"],
                "target_text": lesson["target_text"]
            })
            account_store.save_speaking_refresh(user_id, lesson_id, level_code, generated)
        except ValueError as exc:
            if reserved_refresh:
                account_store.release_speaking_refresh(user_id)
            return jsonify({"error": str(exc)}), 400
        except ai_service.AIServiceError as exc:
            if reserved_refresh:
                account_store.release_speaking_refresh(user_id)
            return jsonify({"error": str(exc)}), 502
        except (RuntimeError, PyMongoError):
            if reserved_refresh:
                account_store.release_speaking_refresh(user_id)
            raise
        return jsonify({"data": generated, "used_today": True})
    except (RuntimeError, PyMongoError) as exc:
        return jsonify({"error": str(exc)}), 503


READING_TIMER_MINUTES = {
    "N5": 5,
    "N4": 6,
    "N3": 7,
    "N2": 8,
    "N1": 9
}


@app.route("/api/reading/generate", methods=["POST"])
def generate_reading_assessment():
    try:
        user = _session_user()
        if not user:
            return jsonify({"error": "Sign in to use reading practice.", "code": "login_required"}), 401
        if not _can_use_pro_features(user):
            return jsonify({
                "error": "AI reading practice is available to Pro accounts only.",
                "code": "pro_required"
            }), 403

        data = request.get_json(silent=True)
        if not isinstance(data, dict):
            return jsonify({"error": "A JSON object is required."}), 400
        level_code = data.get("level")
        if not isinstance(level_code, str) or not level_code.strip():
            return jsonify({"error": "Choose a JLPT level."}), 400
        level = db.get_level_by_code(level_code.strip())
        if not level:
            return jsonify({"error": f"Level {level_code} not found."}), 404

        try:
            generated = ai_service.generate_study_data("reading", {"level": level["code"]})
        except ValueError as exc:
            return jsonify({"error": str(exc)}), 400
        except ai_service.AIServiceError as exc:
            return jsonify({"error": str(exc)}), 502

        timer_seconds = READING_TIMER_MINUTES.get(level["code"].upper(), 5) * 60
        quiz_id = account_store.create_reading_assessment(
            str(user["_id"]), level["code"], generated, timer_seconds
        )
        return jsonify({
            "quiz_id": quiz_id,
            "level": level["code"],
            "title": generated["title"],
            "passage": generated["passage"],
            "questions": [
                {"question": item["question"], "options": item["options"]}
                for item in generated["questions"]
            ],
            "timer_seconds": timer_seconds
        }), 201
    except (RuntimeError, PyMongoError) as exc:
        return jsonify({"error": str(exc)}), 503


@app.route("/api/reading/start", methods=["POST"])
def start_reading_assessment():
    try:
        user = _session_user()
        if not user:
            return jsonify({"error": "Sign in to use reading practice.", "code": "login_required"}), 401
        if not _can_use_pro_features(user):
            return jsonify({
                "error": "AI reading practice is available to Pro accounts only.",
                "code": "pro_required"
            }), 403

        data = request.get_json(silent=True)
        if not isinstance(data, dict) or not isinstance(data.get("quiz_id"), str):
            return jsonify({"error": "A valid reading test is required."}), 400
        assessment = account_store.start_reading_assessment(
            str(user["_id"]), data["quiz_id"]
        )
        if not assessment:
            return jsonify({"error": "This test has expired or has already started."}), 409
        started_at = assessment["started_at"]
        if started_at.tzinfo is None:
            started_at = started_at.replace(tzinfo=timezone.utc)
        return jsonify({
            "timer_seconds": assessment["timer_seconds"],
            "started_at": started_at.isoformat()
        })
    except (RuntimeError, PyMongoError) as exc:
        return jsonify({"error": str(exc)}), 503


def _parse_practice_date(value):
    today = datetime.now(timezone.utc).date()
    if value is None:
        return today
    if not isinstance(value, str) or not re.fullmatch(r"\d{4}-\d{2}-\d{2}", value):
        return None
    try:
        activity_date = date.fromisoformat(value)
    except ValueError:
        return None
    if abs((activity_date - today).days) > 1:
        return None
    return activity_date


@app.route("/api/practice/streaks")
def practice_streaks():
    try:
        user = _session_user()
        if not user:
            return jsonify({"error": "Sign in to view your practice streaks."}), 401
        activity_date = _parse_practice_date(request.args.get("date"))
        if activity_date is None:
            return jsonify({"error": "A valid local date is required."}), 400
        user_id = str(user["_id"])
        return jsonify({
            activity: account_store.get_practice_streak(user_id, activity, activity_date)
            for activity in ("reading", "speaking")
        })
    except (RuntimeError, PyMongoError) as exc:
        return jsonify({"error": str(exc)}), 503


@app.route("/api/practice/streaks/speaking", methods=["POST"])
def record_speaking_streak():
    try:
        user = _session_user()
        if not user:
            return jsonify({"error": "Sign in to save your speaking streak."}), 401
        data = request.get_json(silent=True)
        if not isinstance(data, dict):
            return jsonify({"error": "A JSON object is required."}), 400
        activity_date = _parse_practice_date(data.get("date"))
        if activity_date is None:
            return jsonify({"error": "A valid local date is required."}), 400
        streak = account_store.record_practice_activity(
            str(user["_id"]), "speaking", activity_date
        )
        return jsonify({"streak": streak})
    except (RuntimeError, PyMongoError) as exc:
        return jsonify({"error": str(exc)}), 503


@app.route("/api/reading/submit", methods=["POST"])
def submit_reading_assessment():
    try:
        user = _session_user()
        if not user:
            return jsonify({"error": "Sign in to use reading practice.", "code": "login_required"}), 401
        if not _can_use_pro_features(user):
            return jsonify({
                "error": "AI reading practice is available to Pro accounts only.",
                "code": "pro_required"
            }), 403

        data = request.get_json(silent=True)
        if not isinstance(data, dict):
            return jsonify({"error": "A JSON object is required."}), 400
        quiz_id = data.get("quiz_id")
        answers = data.get("answers")
        activity_date = _parse_practice_date(data.get("date"))
        if (
            not isinstance(quiz_id, str)
            or not isinstance(answers, list)
            or len(answers) != 8
            or any(
                answer is not None
                and (
                    not isinstance(answer, int)
                    or isinstance(answer, bool)
                    or not 0 <= answer < 4
                )
                for answer in answers
            )
            or activity_date is None
        ):
            return jsonify({"error": "A valid test ID, eight answers, and local date are required."}), 400

        assessment = account_store.consume_reading_assessment(
            str(user["_id"]), quiz_id
        )
        if not assessment:
            return jsonify({"error": "This test is not active or has already been submitted."}), 409

        started_at = assessment["started_at"]
        if started_at.tzinfo is None:
            started_at = started_at.replace(tzinfo=timezone.utc)
        elapsed = (datetime.now(timezone.utc) - started_at).total_seconds()
        timed_out = elapsed >= assessment["timer_seconds"]
        submitted_answers = [None] * 8 if elapsed > assessment["timer_seconds"] + 5 else answers
        review = []
        score = 0
        for item, answer in zip(assessment["questions"], submitted_answers):
            correct_index = item["answer_index"]
            correct = answer == correct_index
            score += int(correct)
            review.append({
                "question": item["question"],
                "options": item["options"],
                "selected_index": answer,
                "correct_index": correct_index,
                "correct": correct,
                "explanation": item["explanation"]
            })

        streak = account_store.record_practice_activity(
            str(user["_id"]), "reading", activity_date
        )
        return jsonify({
            "score": score,
            "total": 8,
            "passed": score >= 5,
            "timed_out": timed_out,
            "review": review,
            "streak": streak
        })
    except (RuntimeError, PyMongoError) as exc:
        return jsonify({"error": str(exc)}), 503


def _youtube_oauth_result(result, status=200):
    return render_template("youtube_oauth_result.html", result=result), status


@app.route("/api/youtube/oauth/start")
def start_youtube_oauth():
    try:
        video_id = youtube_service.extract_video_id(request.args.get("url", ""))
    except ValueError as exc:
        return _youtube_oauth_result({"error": str(exc)}, 400)

    client_id = os.environ.get("YOUTUBE_OAUTH_CLIENT_ID")
    client_secret = os.environ.get("YOUTUBE_OAUTH_CLIENT_SECRET")
    redirect_uri = os.environ.get("YOUTUBE_OAUTH_REDIRECT_URI")
    if not client_id or not client_secret or not redirect_uri:
        return _youtube_oauth_result({
            "error": (
                "YouTube import is not configured. Set "
                "YOUTUBE_OAUTH_CLIENT_ID, YOUTUBE_OAUTH_CLIENT_SECRET, and "
                "YOUTUBE_OAUTH_REDIRECT_URI."
            )
        }, 503)

    state = secrets.token_urlsafe(32)
    session["youtube_caption_oauth"] = {"state": state, "video_id": video_id}
    return redirect(youtube_service.build_authorization_url(
        client_id, redirect_uri, state
    ))


@app.route("/api/youtube/oauth/callback")
def youtube_oauth_callback():
    pending = session.pop("youtube_caption_oauth", None)
    state = request.args.get("state", "")
    if (
        not isinstance(pending, dict)
        or not isinstance(pending.get("state"), str)
        or not secrets.compare_digest(pending["state"], state)
    ):
        return _youtube_oauth_result({
            "error": "YouTube authorization expired. Please import the video again."
        }, 400)

    provider_error = request.args.get("error")
    if provider_error:
        return _youtube_oauth_result({
            "error": request.args.get("error_description")
            or "YouTube authorization was not completed."
        }, 400)

    code = request.args.get("code")
    if not code:
        return _youtube_oauth_result({
            "error": "Google did not return an authorization code."
        }, 400)

    try:
        access_token = youtube_service.exchange_authorization_code(
            code,
            os.environ.get("YOUTUBE_OAUTH_CLIENT_ID", ""),
            os.environ.get("YOUTUBE_OAUTH_CLIENT_SECRET", ""),
            os.environ.get("YOUTUBE_OAUTH_REDIRECT_URI", "")
        )
        captions = youtube_service.fetch_japanese_transcript(
            pending["video_id"], access_token
        )
        return _youtube_oauth_result({
            "video_id": pending["video_id"],
            "captions": captions
        })
    except youtube_service.YouTubeServiceError as exc:
        return _youtube_oauth_result({"error": str(exc)}, 502)


@app.route("/api/video/jisho")
def video_jisho_lookup():
    word = request.args.get("word", "").strip()
    try:
        return jsonify({"entries": youtube_service.lookup_jisho_word(word)})
    except ValueError as exc:
        return jsonify({"error": str(exc)}), 400
    except youtube_service.YouTubeServiceError as exc:
        return jsonify({"error": str(exc)}), 502


# --- API Endpoints ---
@app.route("/api/levels", methods=["GET", "POST"])
def levels_endpoint():
    if request.method == "POST":
        data = request.json or {}
        code = data.get("code")
        title = data.get("title")
        description = data.get("description", "")
        if not code or not title:
            return jsonify({"error": "code and title are required"}), 400
        try:
            new_id = db.create_level(code, title, description)
            return jsonify({"success": True, "id": new_id, "code": code}), 201
        except Exception as e:
            return jsonify({"error": str(e)}), 400
    levels = db.get_all_levels()
    return jsonify(levels)

@app.route("/api/vocab", methods=["GET", "POST"])
def vocab_endpoint():
    if request.method == "POST":
        data = request.json or {}
        level_code = data.get("level")
        word = data.get("word")
        reading = data.get("reading")
        meaning = data.get("meaning")
        sentences = data.get("sentences", [])
        if not level_code or not word or not reading or not meaning:
            return jsonify({"error": "level, word, reading, and meaning are required"}), 400
        try:
            new_id = db.add_vocabulary(level_code, word, reading, meaning, sentences)
            return jsonify({"success": True, "id": new_id}), 201
        except Exception as e:
            return jsonify({"error": str(e)}), 400

    level_code = request.args.get("level")
    items = db.get_vocabulary(level_code)
    try:
        user = _session_user()
        if user:
            items.extend(account_store.get_private_study_items(
                str(user["_id"]), "vocab", level_code
            ))
    except (RuntimeError, PyMongoError) as exc:
        return jsonify({"error": str(exc)}), 503
    return jsonify(items)

@app.route("/api/vocab/<item_id>", methods=["DELETE"])
def delete_vocab_endpoint(item_id):
    if item_id.startswith("private-"):
        try:
            user = _session_user()
            if not user:
                return jsonify({"error": "Sign in to delete this private item."}), 401
            deleted = account_store.delete_private_study_item(
                str(user["_id"]), "vocab", item_id
            )
        except (RuntimeError, PyMongoError) as exc:
            return jsonify({"error": str(exc)}), 503
        if not deleted:
            return jsonify({"error": "Private vocabulary item not found."}), 404
    elif item_id.isdigit():
        db.delete_vocabulary(int(item_id))
    else:
        return jsonify({"error": "Vocabulary item not found."}), 404
    return jsonify({"success": True})

@app.route("/api/kanji", methods=["GET", "POST"])
def kanji_endpoint():
    if request.method == "POST":
        data = request.json or {}
        level_code = data.get("level")
        character = data.get("character")
        onyomi = data.get("onyomi", "")
        kunyomi = data.get("kunyomi", "")
        meaning = data.get("meaning")
        compounds = data.get("compounds", [])
        if not level_code or not character or not meaning:
            return jsonify({"error": "level, character, and meaning are required"}), 400
        try:
            new_id = db.add_kanji(level_code, character, onyomi, kunyomi, meaning, compounds)
            return jsonify({"success": True, "id": new_id}), 201
        except Exception as e:
            return jsonify({"error": str(e)}), 400

    level_code = request.args.get("level")
    items = db.get_kanji(level_code)
    try:
        user = _session_user()
        if user:
            items.extend(account_store.get_private_study_items(
                str(user["_id"]), "kanji", level_code
            ))
    except (RuntimeError, PyMongoError) as exc:
        return jsonify({"error": str(exc)}), 503
    return jsonify(items)

@app.route("/api/kanji/<item_id>", methods=["DELETE"])
def delete_kanji_endpoint(item_id):
    if item_id.startswith("private-"):
        try:
            user = _session_user()
            if not user:
                return jsonify({"error": "Sign in to delete this private item."}), 401
            deleted = account_store.delete_private_study_item(
                str(user["_id"]), "kanji", item_id
            )
        except (RuntimeError, PyMongoError) as exc:
            return jsonify({"error": str(exc)}), 503
        if not deleted:
            return jsonify({"error": "Private kanji item not found."}), 404
    elif item_id.isdigit():
        db.delete_kanji(int(item_id))
    else:
        return jsonify({"error": "Kanji item not found."}), 404
    return jsonify({"success": True})

@app.route("/api/grammar", methods=["GET", "POST"])
def grammar_endpoint():
    if request.method == "POST":
        data = request.json or {}
        level_code = data.get("level")
        title = data.get("title")
        structure = data.get("structure", "")
        meaning = data.get("meaning")
        sentences = data.get("sentences", [])
        if not level_code or not title or not meaning:
            return jsonify({"error": "level, title, and meaning are required"}), 400
        try:
            new_id = db.add_grammar(level_code, title, structure, meaning, sentences)
            return jsonify({"success": True, "id": new_id}), 201
        except Exception as e:
            return jsonify({"error": str(e)}), 400

    level_code = request.args.get("level")
    items = db.get_grammar(level_code)
    return jsonify(items)

@app.route("/api/grammar/<int:item_id>", methods=["DELETE"])
def delete_grammar_endpoint(item_id):
    db.delete_grammar(item_id)
    return jsonify({"success": True})

@app.route("/api/speaking", methods=["GET", "POST"])
def speaking_endpoint():
    if request.method == "POST":
        data = request.json or {}
        level_code = data.get("level")
        title = data.get("title")
        target_text = data.get("target_text")
        furigana_text = data.get("furigana_text", "")
        english_translation = data.get("english_translation", "")
        vocabulary_notes = data.get("vocabulary_notes", [])
        if not level_code or not title or not target_text:
            return jsonify({"error": "level, title, and target_text are required"}), 400
        try:
            new_id = db.add_speaking_lesson(level_code, title, target_text, furigana_text, english_translation, vocabulary_notes)
            return jsonify({"success": True, "id": new_id}), 201
        except Exception as e:
            return jsonify({"error": str(e)}), 400

    level_code = request.args.get("level")
    items = db.get_speaking_lessons(level_code)
    return jsonify(items)

def _parse_id_list(param_name):
    raw = request.args.get(param_name)
    if raw is None or raw.strip() == "":
        return None
    ids = []
    for part in raw.split(","):
        part = part.strip()
        if part.isdigit():
            ids.append(int(part))
    return ids

# --- Quizzes / Games ---
@app.route("/api/quiz/vocab")
def quiz_vocab():
    level_code = request.args.get("level", "N5")
    mode = request.args.get("mode", "word_to_meaning")
    count = int(request.args.get("count", 10))
    include_ids = _parse_id_list("include_ids")
    exclude_ids = _parse_id_list("exclude_ids")
    quiz = db.generate_vocab_quiz(level_code, mode=mode, count=count, include_ids=include_ids, exclude_ids=exclude_ids)
    return jsonify(quiz)

@app.route("/api/quiz/kanji")
def quiz_kanji():
    level_code = request.args.get("level", "N5")
    count = int(request.args.get("count", 10))
    include_ids = _parse_id_list("include_ids")
    exclude_ids = _parse_id_list("exclude_ids")
    quiz = db.generate_kanji_quiz(level_code, count=count, include_ids=include_ids, exclude_ids=exclude_ids)
    return jsonify(quiz)

@app.route("/api/quiz/grammar")
def quiz_grammar():
    level_code = request.args.get("level", "N5")
    count = int(request.args.get("count", 10))
    include_ids = _parse_id_list("include_ids")
    exclude_ids = _parse_id_list("exclude_ids")
    quiz = db.generate_grammar_quiz(level_code, count=count, include_ids=include_ids, exclude_ids=exclude_ids)
    return jsonify(quiz)

# --- Speech Accuracy Checker ---
@app.route("/api/check-speech", methods=["POST"])
def check_speech():
    data = request.json or {}
    target = data.get("target", "")
    spoken = data.get("spoken", "")

    accuracy, dist = calculate_similarity(target, spoken)

    grade = "Needs Practice"
    badge_color = "red"
    message = "Keep practicing! Speak clearly and try matching the pronunciation rhythm."
    if accuracy >= 90:
        grade = "Mastered! (完璧)"
        badge_color = "emerald"
        message = "Fantastic pronunciation! Your Japanese speaking is extremely clear and accurate."
    elif accuracy >= 75:
        grade = "Great Job! (大変よくできました)"
        badge_color = "blue"
        message = "Great effort! Most words and rhythms were clear and recognizable."
    elif accuracy >= 50:
        grade = "Good Attempt (がんばりました)"
        badge_color = "amber"
        message = "Good start! Some words were missed or heard differently. Try listening to the native model again."

    return jsonify({
        "accuracy": accuracy,
        "grade": grade,
        "badge_color": badge_color,
        "message": message,
        "target_normalized": normalize_japanese(target),
        "spoken_normalized": normalize_japanese(spoken),
        "edit_distance": dist
    })

if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=True)
