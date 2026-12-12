import unittest
import json
import os
import tempfile
from datetime import date, datetime, timedelta, timezone
from email.utils import parsedate_to_datetime
from io import BytesIO
from urllib.error import HTTPError
from unittest.mock import MagicMock, patch
from app import app
import account_store
import ai_service
import database as db
from seed_data import SEED_GRAMMAR

class JapaneseStudyAppTests(unittest.TestCase):
    def setUp(self):
        self.client = app.test_client()

    def test_homepage(self):
        response = self.client.get('/')
        self.assertEqual(response.status_code, 200)
        self.assertIn(b"Nihongo Dojo", response.data)
        self.assertIn("毎日の一歩が、".encode("utf-8"), response.data)
        self.assertIn("日本語の自信に。".encode("utf-8"), response.data)
        self.assertIn(b"landing-features", response.data)
        self.assertIn(b"form-account-login", response.data)
        self.assertNotIn(b"tab-vocab", response.data)

    @patch("app._session_user", return_value={"_id": "test-user", "is_pro": True})
    def test_signed_in_homepage_shows_study_dashboard(self, _mock_user):
        response = self.client.get("/")
        self.assertEqual(response.status_code, 200)
        self.assertIn(b"Speaking Lab", response.data)
        self.assertIn(b"Export PDF", response.data)
        self.assertIn(b"Favorite Words", response.data)
        self.assertIn(b"tab-vocab", response.data)
        self.assertNotIn(b"video-practice", response.data)
        self.assertNotIn(b"Import transcript", response.data)

    def test_favicon_is_available(self):
        response = self.client.get("/static/favicon.svg")

        self.assertEqual(response.status_code, 200)
        self.assertIn(b"<svg", response.data)
        response.close()
        self.assertNotIn(b"landing-features", response.data)

    def test_video_import_routes_are_removed(self):
        routes = (
            "/api/youtube/oauth/start?url=https%3A%2F%2Fyoutu.be%2Fabcdefghijk",
            "/api/youtube/oauth/callback",
            "/api/video/jisho?word=%E7%B7%B4%E7%BF%92"
        )
        for route in routes:
            with self.subTest(route=route):
                self.assertEqual(self.client.get(route).status_code, 404)

    @patch("app.account_store.get_user_by_email")
    @patch("app.check_password_hash", return_value=True)
    def test_login_session_persists_for_seven_days_without_sliding(
        self, _mock_check_password, mock_get_user
    ):
        user = {
            "_id": "507f1f77bcf86cd799439011",
            "email": "learner@example.com",
            "password_hash": "hashed-password",
            "created_at": datetime.now(timezone.utc),
            "is_pro": False,
            "is_admin": False
        }
        mock_get_user.return_value = user

        response = self.client.post("/api/auth/login", json={
            "email": user["email"],
            "password": "test-password"
        })

        self.assertEqual(response.status_code, 200)
        cookie = response.headers["Set-Cookie"]
        expires = next(
            part.removeprefix("Expires=")
            for part in cookie.split("; ")
            if part.startswith("Expires=")
        )
        remaining = parsedate_to_datetime(expires) - datetime.now(timezone.utc)
        self.assertGreater(remaining, timedelta(days=6, hours=23))
        self.assertLessEqual(remaining, timedelta(days=7))
        self.assertIn("HttpOnly", cookie)
        with self.client.session_transaction() as browser_session:
            self.assertTrue(browser_session.permanent)
            self.assertEqual(browser_session["user_id"], user["_id"])

        with patch("app.account_store.get_user_by_id", return_value=user):
            next_response = self.client.get("/api/auth/me")
        self.assertIsNone(next_response.headers.get("Set-Cookie"))

    @patch.dict("os.environ", {"JLPT_ADMIN_EMAIL": "admin@example.com"})
    @patch("app.account_store.get_user_by_id")
    def test_configured_admin_email_can_open_admin_dashboard(self, mock_get_user):
        mock_get_user.return_value = {
            "_id": "test-admin",
            "email": "admin@example.com",
            "is_admin": False
        }
        with self.client.session_transaction() as user_session:
            user_session["user_id"] = "test-admin"

        response = self.client.get("/admin")

        self.assertEqual(response.status_code, 200)
        self.assertIn(b"Account management", response.data)
        self.assertIn(b"admin@example.com", response.data)

    @patch("app._session_user", return_value={"_id": "free-user", "is_admin": False})
    def test_non_admin_cannot_open_admin_dashboard(self, _mock_user):
        response = self.client.get("/admin")
        self.assertEqual(response.status_code, 302)
        self.assertEqual(response.headers["Location"], "/")

    def test_get_levels(self):
        response = self.client.get('/api/levels')
        self.assertEqual(response.status_code, 200)
        levels = json.loads(response.data)
        self.assertTrue(len(levels) >= 3)
        codes = [lvl["code"] for lvl in levels]
        self.assertIn("N5", codes)
        self.assertIn("N4", codes)
        self.assertIn("N3", codes)

    def test_vocab_endpoints(self):
        # GET N5 vocab
        response = self.client.get('/api/vocab?level=N5')
        self.assertEqual(response.status_code, 200)
        vocab = json.loads(response.data)
        self.assertTrue(len(vocab) >= 1)
        self.assertTrue("sentences" in vocab[0])
        self.assertTrue(len(vocab[0]["sentences"]) >= 2)

        # POST new vocab
        payload = {
            "level": "N5",
            "word": "飲む",
            "reading": "のむ",
            "meaning": "to drink",
            "sentences": [
                {"japanese": "お茶を飲みます。", "reading": "おちゃを のみます。", "english": "I drink tea."},
                {"japanese": "水をたくさん飲みました。", "reading": "みずを たくさん のみました。", "english": "I drank a lot of water."}
            ]
        }
        res_post = self.client.post('/api/vocab', json=payload)
        self.assertEqual(res_post.status_code, 201)
        new_id = json.loads(res_post.data)["id"]

        # Delete it to keep clean
        res_del = self.client.delete(f'/api/vocab/{new_id}')
        self.assertEqual(res_del.status_code, 200)

    def test_kanji_endpoints(self):
        response = self.client.get('/api/kanji?level=N5')
        self.assertEqual(response.status_code, 200)
        kanji = json.loads(response.data)
        self.assertTrue(len(kanji) >= 1)
        self.assertTrue(len(kanji[0]["compounds"]) >= 2)

    def test_grammar_endpoints(self):
        response = self.client.get('/api/grammar?level=N5')
        self.assertEqual(response.status_code, 200)
        grammar = json.loads(response.data)
        self.assertTrue(len(grammar) >= 1)
        self.assertTrue(len(grammar[0]["sentences"]) >= 2)

    def test_existing_database_receives_n4_grammar_seed(self):
        db.init_db()
        response = self.client.get('/api/grammar?level=N4')
        self.assertEqual(response.status_code, 200)
        grammar = json.loads(response.data)
        titles = {item["title"] for item in grammar}
        self.assertTrue({item["title"] for item in SEED_GRAMMAR["N4"]}.issubset(titles))
        self.assertEqual(len(titles), len(grammar))
        self.assertTrue(all(
            item["structure"]
            and 2 <= len(item["sentences"]) <= 3
            and all(sentence.get("japanese") and sentence.get("english") for sentence in item["sentences"])
            for item in grammar
        ))

    def test_n3_vocab_seed_is_removed_without_deleting_custom_vocab(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            with patch.object(db, "DB_PATH", os.path.join(temp_dir, "test.db")):
                db.init_db()
                self.assertEqual(db.get_vocabulary("N3"), [])
                self.assertTrue(db.get_vocabulary("N4"))

                conn = db.get_connection()
                n3_id = conn.execute(
                    "SELECT id FROM levels WHERE code = 'N3'"
                ).fetchone()["id"]
                conn.execute(
                    "INSERT INTO vocabulary (level_id, word, reading, meaning, sentences) "
                    "VALUES (?, ?, ?, ?, ?)",
                    (n3_id, "解決する", "かいけつする",
                     "to solve; to resolve (a problem)", "[]")
                )
                conn.execute("DELETE FROM schema_migrations")
                conn.commit()
                conn.close()

                custom_id = db.add_vocabulary(
                    "N3", "自作単語", "じさくたんご", "my custom word", []
                )
                db.init_db()

                n3_vocab = db.get_vocabulary("N3")
                self.assertEqual([item["id"] for item in n3_vocab], [custom_id])
                self.assertTrue(db.get_vocabulary("N4"))

    def test_quiz_item_filters(self):
        response = self.client.get('/api/vocab?level=N5')
        items = json.loads(response.data)
        self.assertGreaterEqual(len(items), 2)
        first_id = items[0]["id"]

        learned = self.client.get(f'/api/quiz/vocab?level=N5&include_ids={first_id}')
        self.assertEqual(learned.status_code, 200)
        self.assertEqual([item["id"] for item in json.loads(learned.data)], [first_id])

        remaining = self.client.get(f'/api/quiz/vocab?level=N5&exclude_ids={first_id}')
        self.assertEqual(remaining.status_code, 200)
        self.assertNotIn(first_id, [item["id"] for item in json.loads(remaining.data)])

    @patch("app.account_store.get_private_study_items")
    @patch("app._session_user", return_value={"_id": "test-user"})
    def test_vocab_quiz_includes_private_words_from_selected_level(self, _mock_user, mock_private_items):
        private_items = [
            {
                "id": f"private-{index:024x}",
                "level_code": "N3",
                "word": f"単語{index}",
                "reading": f"たんご{index}",
                "meaning": f"word {index}",
                "sentences": [],
                "is_private": True
            }
            for index in range(1, 6)
        ]
        mock_private_items.return_value = private_items

        response = self.client.get("/api/quiz/vocab?level=N3")

        self.assertEqual(response.status_code, 200)
        quiz = json.loads(response.data)
        self.assertEqual(len(quiz), 5)
        self.assertEqual(
            {item["id"] for item in quiz},
            {item["id"] for item in private_items}
        )
        filtered_response = self.client.get(
            f"/api/quiz/vocab?level=N3&include_ids={private_items[2]['id']}"
        )
        self.assertEqual(filtered_response.status_code, 200)
        self.assertEqual(
            [item["id"] for item in json.loads(filtered_response.data)],
            [private_items[2]["id"]]
        )
        self.assertEqual(mock_private_items.call_count, 2)

    @patch("app.account_store.get_favorite_vocabulary", return_value=[
        {"id": "favorite-507f1f77bcf86cd799439011", "word": "懐かしい"}
    ])
    @patch("app._session_user", return_value={"_id": "test-user"})
    def test_favorite_words_are_loaded_for_the_signed_in_account(
        self, _mock_user, mock_get_favorites
    ):
        response = self.client.get("/api/favorites")

        self.assertEqual(response.status_code, 200)
        self.assertEqual(json.loads(response.data)[0]["word"], "懐かしい")
        mock_get_favorites.assert_called_once_with("test-user")

    @patch("app.account_store.delete_favorite_vocabulary", return_value=True)
    @patch("app._session_user", return_value={"_id": "test-user"})
    def test_favorite_delete_is_scoped_to_signed_in_account(self, _mock_user, mock_delete):
        item_id = "favorite-507f1f77bcf86cd799439011"

        response = self.client.delete(f"/api/favorites/{item_id}")

        self.assertEqual(response.status_code, 200)
        mock_delete.assert_called_once_with("test-user", item_id)

    @patch("app.account_store.add_favorite_vocabulary")
    @patch("app.ai_service.generate_study_data")
    @patch("app._session_user", return_value={"_id": "test-user", "is_pro": True})
    def test_ai_add_favorite_is_not_bound_to_a_jlpt_level(
        self, _mock_user, mock_generate, mock_save
    ):
        generated = {
            "word": "懐かしい",
            "reading": "なつかしい",
            "meaning": "nostalgic",
            "sentences": []
        }
        saved = {"id": "favorite-507f1f77bcf86cd799439011", **generated}
        mock_generate.return_value = generated
        mock_save.return_value = saved

        response = self.client.post("/api/ai/add-favorite", json={"word": "懐かしい"})

        self.assertEqual(response.status_code, 201)
        self.assertEqual(json.loads(response.data)["item"]["id"], saved["id"])
        mock_generate.assert_called_once_with("vocab", {
            "level_independent": True,
            "word": "懐かしい"
        })
        mock_save.assert_called_once_with("test-user", generated)

    def test_speaking_endpoints(self):
        response = self.client.get('/api/speaking?level=N5')
        self.assertEqual(response.status_code, 200)
        speaking = json.loads(response.data)
        self.assertTrue(len(speaking) >= 1)
        self.assertTrue(len(speaking[0]["target_text"]) > 10)

    def test_quiz_generators(self):
        # Vocab Quiz Word to Meaning
        res_v1 = self.client.get('/api/quiz/vocab?level=N5&mode=word_to_meaning')
        self.assertEqual(res_v1.status_code, 200)
        quiz_v1 = json.loads(res_v1.data)
        self.assertTrue(len(quiz_v1) >= 1)
        self.assertEqual(len(quiz_v1[0]["options"]), 4)

        # Vocab Quiz Meaning to Word
        res_v2 = self.client.get('/api/quiz/vocab?level=N5&mode=meaning_to_word')
        self.assertEqual(res_v2.status_code, 200)
        quiz_v2 = json.loads(res_v2.data)
        self.assertTrue(len(quiz_v2) >= 1)
        self.assertEqual(len(quiz_v2[0]["options"]), 4)

        # Kanji Quiz
        res_k = self.client.get('/api/quiz/kanji?level=N5')
        self.assertEqual(res_k.status_code, 200)
        quiz_k = json.loads(res_k.data)
        self.assertTrue(len(quiz_k) >= 1)

        # Grammar Quiz
        res_g = self.client.get('/api/quiz/grammar?level=N5')
        self.assertEqual(res_g.status_code, 200)
        quiz_g = json.loads(res_g.data)
        self.assertTrue(len(quiz_g) >= 1)

    def test_speech_accuracy_checker(self):
        target = "私は毎朝七時に起きます。朝ご飯にパンと卵を食べます。"
        spoken = "私は毎朝七時に起きます。朝ごはんにパンと卵を食べます。"
        res = self.client.post('/api/check-speech', json={"target": target, "spoken": spoken})
        self.assertEqual(res.status_code, 200)
        data = json.loads(res.data)
        self.assertTrue(data["accuracy"] > 85.0)
        self.assertIn("grade", data)
        self.assertIn("message", data)

    @patch("app._session_user", return_value=None)
    def test_ai_generation_requires_signed_in_pro_account(self, _mock_user):
        response = self.client.post("/api/ai/generate", json={"type": "vocab", "word": "食べる"})
        self.assertEqual(response.status_code, 401)

    @patch("app._session_user", return_value={"is_pro": False})
    def test_ai_generation_rejects_free_accounts(self, _mock_user):
        response = self.client.post("/api/ai/generate", json={"type": "vocab", "word": "食べる"})
        self.assertEqual(response.status_code, 403)
        self.assertEqual(json.loads(response.data)["code"], "pro_required")

    @patch("app._session_user", return_value={"_id": "free-user", "is_pro": False})
    def test_reading_generation_requires_pro_account(self, _mock_user):
        response = self.client.post("/api/reading/generate", json={"level": "N5"})
        self.assertEqual(response.status_code, 403)
        self.assertEqual(json.loads(response.data)["code"], "pro_required")

    @patch("app.ai_service.generate_study_data", side_effect=ai_service.AIServiceError(
        "Gemini request failed (HTTP 429): Quota exceeded."
    ))
    @patch("app.db.get_level_by_code", return_value={"code": "N4"})
    @patch("app._session_user", return_value={"_id": "pro-user", "is_pro": True})
    def test_reading_generation_surfaces_gemini_error(self, _mock_user, _mock_level, _mock_generate):
        response = self.client.post("/api/reading/generate", json={"level": "N4"})

        self.assertEqual(response.status_code, 502)
        self.assertEqual(
            json.loads(response.data)["error"],
            "Gemini request failed (HTTP 429): Quota exceeded."
        )

    @patch("app.account_store.create_reading_assessment", return_value="quiz-id")
    @patch("app.ai_service.generate_study_data")
    @patch("app.db.get_level_by_code", return_value={"code": "N2"})
    @patch("app._session_user", return_value={"_id": "pro-user", "is_pro": True})
    def test_reading_generation_hides_answers_and_uses_level_timer(
        self, _mock_user, _mock_level, mock_generate, mock_save
    ):
        questions = [
            {
                "question": f"質問 {index + 1}",
                "options": ["選択肢一", "選択肢二", "選択肢三", "選択肢四"],
                "answer_index": 2,
                "explanation": "本文に書いてあります。"
            }
            for index in range(8)
        ]
        mock_generate.return_value = {
            "title": "町の生活",
            "passage": "日本語の文章です。" * 50,
            "questions": questions
        }

        response = self.client.post("/api/reading/generate", json={"level": "N2"})

        self.assertEqual(response.status_code, 201)
        result = json.loads(response.data)
        self.assertEqual(result["timer_seconds"], 8 * 60)
        self.assertEqual(len(result["questions"]), 8)
        self.assertNotIn("answer_index", result["questions"][0])
        mock_generate.assert_called_once_with("reading", {"level": "N2"})
        mock_save.assert_called_once_with("pro-user", "N2", mock_generate.return_value, 8 * 60)
        self.assertEqual(mock_save.call_args.args[2]["questions"][0]["answer_index"], 2)

    @patch("app.account_store.start_reading_assessment")
    @patch("app._session_user", return_value={"_id": "pro-user", "is_pro": True})
    def test_reading_test_starts_timer_only_after_start_request(self, _mock_user, mock_start):
        started_at = datetime.now(timezone.utc)
        mock_start.return_value = {"timer_seconds": 300, "started_at": started_at}

        response = self.client.post("/api/reading/start", json={"quiz_id": "quiz-id"})

        self.assertEqual(response.status_code, 200)
        result = json.loads(response.data)
        self.assertEqual(result["timer_seconds"], 300)
        self.assertEqual(result["started_at"], started_at.isoformat())
        mock_start.assert_called_once_with("pro-user", "quiz-id")

    @patch("app.account_store.record_practice_activity")
    @patch("app.account_store.consume_reading_assessment")
    @patch("app._session_user", return_value={"_id": "pro-user", "is_pro": True})
    def test_failed_reading_attempt_still_records_streak(self, _mock_user, mock_consume, mock_record):
        mock_consume.return_value = {
            "started_at": datetime.now(timezone.utc),
            "timer_seconds": 300,
            "questions": [
                {
                    "question": f"質問 {index + 1}",
                    "options": ["選択肢一", "選択肢二", "選択肢三", "選択肢四"],
                    "answer_index": 1,
                    "explanation": "本文に書いてあります。"
                }
                for index in range(8)
            ]
        }
        mock_record.return_value = {
            "activity": "reading",
            "days_completed": [0],
            "week_complete": False,
            "streak_weeks": 0
        }

        response = self.client.post(
            "/api/reading/submit",
            json={"quiz_id": "quiz-id", "answers": [0] * 8, "date": "2026-12-09"}
        )

        self.assertEqual(response.status_code, 200)
        result = json.loads(response.data)
        self.assertEqual(result["score"], 0)
        self.assertFalse(result["passed"])
        self.assertEqual(result["streak"]["days_completed"], [0])
        mock_record.assert_called_once()

    @patch("app.account_store.record_practice_activity")
    @patch("app._session_user", return_value={"_id": "study-user", "is_pro": False})
    def test_speaking_attempt_records_streak(self, _mock_user, mock_record):
        mock_record.return_value = {
            "activity": "speaking",
            "days_completed": [2],
            "week_complete": False,
            "streak_weeks": 0
        }

        response = self.client.post(
            "/api/practice/streaks/speaking",
            json={"date": "2026-12-09"}
        )

        self.assertEqual(response.status_code, 200)
        self.assertEqual(json.loads(response.data)["streak"]["days_completed"], [2])
        mock_record.assert_called_once()

    @patch("account_store.get_database")
    def test_recording_seventh_practice_day_completes_the_week(self, mock_get_database):
        collection = MagicMock()
        mock_get_database.return_value.practice_streak_weeks = collection
        today = date.today()
        week_start = today - timedelta(days=today.weekday())
        complete_week = {"days_completed": list(range(7)), "week_complete": True}
        collection.find_one.side_effect = [
            {"days_completed": list(range(7))},
            complete_week
        ]
        collection.find.return_value = [{"week_start": week_start.isoformat()}]

        streak = account_store.record_practice_activity(
            "user-1", "reading", week_start + timedelta(days=6)
        )

        self.assertEqual(streak["streak_weeks"], 1)
        self.assertTrue(streak["week_complete"])
        collection.update_one.assert_any_call(
            {
                "user_id": "user-1",
                "activity": "reading",
                "week_start": week_start.isoformat()
            },
            {"$set": {"week_complete": True}}
        )

    def test_kanji_ai_result_allows_missing_kunyomi(self):
        result = {
            "onyomi": "チュウ",
            "kunyomi": "",
            "meaning": "stop, reside, station",
            "compounds": [
                {
                    "word": "駐車場",
                    "reading": "ちゅうしゃじょう",
                    "meaning": "parking lot",
                    "sentence": "車を駐車場に止めてください。",
                    "sentence_en": "Please park your car in the parking lot."
                },
                {
                    "word": "駐輪場",
                    "reading": "ちゅうりんじょう",
                    "meaning": "bicycle parking lot",
                    "sentence": "自転車は駐輪場に置いてください。",
                    "sentence_en": "Please leave your bicycle in the bicycle parking area."
                },
                {
                    "word": "駐在",
                    "reading": "ちゅうざい",
                    "meaning": "stationed",
                    "sentence": "彼はアメリカに駐在している。",
                    "sentence_en": "He is stationed in America."
                }
            ]
        }

        validated = ai_service._validate_result("kanji", result)

        self.assertEqual(validated["kunyomi"], "")
        self.assertEqual(len(validated["compounds"]), 3)

    def test_speaking_ai_result_requires_furigana_matching_paragraph(self):
        result = {
            "target_text": "漢字です。",
            "english_translation": "It is kanji.",
            "furigana": [
                {"text": "漢字", "reading": "かんじ"},
                {"text": "です。", "reading": ""}
            ],
            "vocabulary_notes": ["漢字", "です", "文章"]
        }

        validated = ai_service._validate_result("speaking", result)
        self.assertEqual("".join(item["text"] for item in validated["furigana"]), validated["target_text"])

        result["furigana"][1]["text"] = "ます。"
        with self.assertRaises(ai_service.AIServiceError):
            ai_service._validate_result("speaking", result)

    def test_reading_ai_result_requires_eight_valid_questions(self):
        prompt = ai_service._prompt_for("reading", {"level": "N4"})
        self.assertIn("answer_index", prompt)
        self.assertIn("same response", prompt)

        result = {
            "title": "町の生活",
            "passage": "日本語の文章です。" * 50,
            "questions": [
                {
                    "question": f"質問 {index + 1}",
                    "options": ["選択肢一", "選択肢二", "選択肢三", "選択肢四"],
                    "answer_index": 1,
                    "explanation": "本文に書いてあります。"
                }
                for index in range(8)
            ]
        }

        validated = ai_service._validate_result("reading", result)
        self.assertEqual(len(validated["questions"]), 8)

        result["questions"][0]["answer_index"] = 4
        with self.assertRaises(ai_service.AIServiceError):
            ai_service._validate_result("reading", result)

    @patch.dict("os.environ", {"GEMINI_API_KEY": "test-key"})
    @patch("ai_service.urlopen")
    def test_gemini_http_error_includes_provider_message(self, mock_urlopen):
        error_body = json.dumps({
            "error": {"message": "The provided API key is invalid."}
        }).encode("utf-8")
        mock_urlopen.side_effect = HTTPError(
            "https://example.test/generate",
            403,
            "Forbidden",
            hdrs=None,
            fp=BytesIO(error_body)
        )

        with self.assertRaisesRegex(
            ai_service.AIServiceError,
            "Gemini request failed \\(HTTP 403\\): The provided API key is invalid"
        ):
            ai_service.generate_study_data("reading", {"level": "N4"})

    @patch.dict("os.environ", {"GEMINI_API_KEY": "test-key"})
    @patch("ai_service.urlopen")
    def test_kanji_ai_response_adds_character_field_for_form(self, mock_urlopen):
        provider_result = {
            "onyomi": "チュウ",
            "kunyomi": "",
            "meaning": "stop, reside, station",
            "compounds": [
                {"word": "駐車場", "reading": "ちゅうしゃじょう", "meaning": "parking lot",
                 "sentence": "車を駐車場に止めてください。", "sentence_en": "Please park your car."},
                {"word": "駐輪場", "reading": "ちゅうりんじょう", "meaning": "bicycle parking",
                 "sentence": "自転車は駐輪場に置いてください。", "sentence_en": "Park your bicycle."}
            ]
        }
        response_body = json.dumps({
            "candidates": [{"content": {"parts": [{"text": json.dumps(provider_result)}]}}]
        }).encode("utf-8")
        http_response = MagicMock()
        http_response.__enter__.return_value = http_response
        http_response.read.return_value = response_body
        mock_urlopen.return_value = http_response

        generated = ai_service.generate_study_data("kanji", {"level": "N3", "character": "駐"})

        self.assertEqual(generated["character"], "駐")
        self.assertEqual(generated["kunyomi"], "")

    @patch.dict("os.environ", {"GEMINI_API_KEY": "test-key"})
    @patch("ai_service.urlopen")
    def test_vocab_ai_accepts_singleton_array_and_sentence_meaning_alias(self, mock_urlopen):
        provider_result = [{
            "word": "駐",
            "reading": "ちゅう",
            "meaning": "parking, stopping",
            "sentences": [
                {
                    "japanese": "ここに車を駐めることはできません。",
                    "reading": "ここにくるまをとめることはできません。",
                    "meaning": "You cannot park your car here."
                },
                {
                    "japanese": "駅の近くに一時駐輪した。",
                    "reading": "えきのちかくにいちじちゅうりんした。",
                    "meaning": "I parked my bicycle temporarily near the station."
                }
            ]
        }]
        response_body = json.dumps({
            "candidates": [{"content": {"parts": [{"text": json.dumps(provider_result, ensure_ascii=False)}]}}]
        }).encode("utf-8")
        http_response = MagicMock()
        http_response.__enter__.return_value = http_response
        http_response.read.return_value = response_body
        mock_urlopen.return_value = http_response

        generated = ai_service.generate_study_data(
            "vocab",
            {"level": "N3", "word": "駐"}
        )

        self.assertEqual(generated["word"], "駐")
        self.assertEqual(generated["sentences"][0]["english"], "You cannot park your car here.")

    @patch("app.ai_service.generate_study_data")
    @patch("app._session_user", return_value={"_id": "test-user", "is_pro": True})
    def test_pro_account_can_generate_vocabulary_data(self, _mock_user, mock_generate):
        mock_generate.return_value = {
            "reading": "たべる",
            "meaning": "to eat",
            "sentences": [
                {"japanese": "りんごを食べます。", "reading": "りんごをたべます。", "english": "I eat an apple."},
                {"japanese": "朝ご飯を食べました。", "reading": "あさごはんをたべました。", "english": "I ate breakfast."}
            ]
        }
        response = self.client.post(
            "/api/ai/generate",
            json={"type": "vocab", "level": "N5", "word": "食べる"}
        )
        self.assertEqual(response.status_code, 200)
        self.assertEqual(json.loads(response.data)["data"]["reading"], "たべる")
        mock_generate.assert_called_once()

    @patch("app.ai_service.generate_study_data")
    @patch("app._session_user", return_value={"_id": "admin-user", "is_admin": True, "is_pro": False})
    def test_admin_can_generate_ai_without_pro_plan(self, _mock_user, mock_generate):
        mock_generate.return_value = {"reading": "たべる"}

        response = self.client.post(
            "/api/ai/generate",
            json={"type": "vocab", "level": "N5", "word": "食べる"}
        )

        self.assertEqual(response.status_code, 200)

    @patch("app.account_store.add_private_study_item")
    @patch("app.ai_service.generate_study_data")
    @patch("app._session_user", return_value={"_id": "admin-user", "is_admin": True, "is_pro": False})
    def test_admin_can_use_ai_add_without_pro_plan(self, _mock_user, mock_generate, mock_save):
        mock_generate.return_value = {"word": "食べる"}
        mock_save.return_value = {"id": "private-item", "word": "食べる"}

        response = self.client.post("/api/ai/add-item", json={
            "type": "vocab",
            "level": "N5",
            "term": "食べる"
        })

        self.assertEqual(response.status_code, 201)
        mock_save.assert_called_once()

    @patch("app.account_store.add_private_study_item")
    @patch("app.ai_service.generate_study_data")
    @patch("app._session_user", return_value={"_id": "test-user", "is_pro": True})
    def test_ai_add_generates_and_saves_private_vocabulary_in_one_request(
        self, _mock_user, mock_generate, mock_save
    ):
        generated = {
            "word": "引っ越す",
            "reading": "ひっこす",
            "meaning": "to move house",
            "sentences": [
                {"japanese": "来月引っ越します。", "reading": "らいげつひっこします。", "english": "I am moving next month."},
                {"japanese": "東京に引っ越しました。", "reading": "とうきょうにひっこしました。", "english": "I moved to Tokyo."}
            ]
        }
        saved = {"id": "private-507f1f77bcf86cd799439011", **generated}
        mock_generate.return_value = generated
        mock_save.return_value = saved

        response = self.client.post("/api/ai/add-item", json={
            "type": "vocab",
            "level": "N5",
            "term": "引っ越す"
        })

        self.assertEqual(response.status_code, 201)
        self.assertEqual(json.loads(response.data)["item"]["id"], saved["id"])
        mock_save.assert_called_once_with("test-user", "vocab", "N5", generated)

    @patch("app.account_store.add_private_study_item")
    @patch("app.ai_service.generate_study_data")
    @patch("app._session_user", return_value={"_id": "test-user", "is_pro": True})
    def test_ai_add_generates_and_saves_private_kanji_in_one_request(
        self, _mock_user, mock_generate, mock_save
    ):
        generated = {
            "character": "駐",
            "onyomi": "チュウ",
            "kunyomi": "",
            "meaning": "stop, reside, station",
            "compounds": [
                {"word": "駐車場", "reading": "ちゅうしゃじょう", "meaning": "parking lot",
                 "sentence": "車を駐車場に止めてください。", "sentence_en": "Please park your car."},
                {"word": "駐輪場", "reading": "ちゅうりんじょう", "meaning": "bicycle parking",
                 "sentence": "自転車は駐輪場に置いてください。", "sentence_en": "Park your bicycle."}
            ]
        }
        saved = {"id": "private-507f1f77bcf86cd799439012", **generated}
        mock_generate.return_value = generated
        mock_save.return_value = saved

        response = self.client.post("/api/ai/add-item", json={
            "type": "kanji",
            "level": "N3",
            "term": "駐"
        })

        self.assertEqual(response.status_code, 201)
        self.assertEqual(json.loads(response.data)["item"]["character"], "駐")
        mock_save.assert_called_once_with("test-user", "kanji", "N3", generated)

    @patch("app.account_store.add_private_study_item")
    @patch("app._session_user", return_value={"_id": "free-user", "is_pro": False})
    def test_free_account_cannot_use_one_step_ai_add(self, _mock_user, mock_save):
        response = self.client.post("/api/ai/add-item", json={
            "type": "vocab",
            "level": "N5",
            "term": "食べる"
        })

        self.assertEqual(response.status_code, 403)
        mock_save.assert_not_called()

    @patch("app.account_store.get_private_study_items", return_value=[{
        "id": "private-507f1f77bcf86cd799439011",
        "level_code": "N5",
        "word": "引っ越す",
        "reading": "ひっこす",
        "meaning": "to move house",
        "sentences": [],
        "is_private": True
    }])
    @patch("app._session_user", return_value={"_id": "test-user"})
    def test_vocab_list_includes_only_current_users_private_items(self, _mock_user, mock_private_items):
        response = self.client.get("/api/vocab?level=N5")

        self.assertEqual(response.status_code, 200)
        items = json.loads(response.data)
        self.assertIn("private-507f1f77bcf86cd799439011", [item["id"] for item in items])
        mock_private_items.assert_called_once_with("test-user", "vocab", "N5")

    @patch("app.account_store.get_private_study_items")
    @patch("app._session_user", return_value={"_id": "test-user"})
    def test_private_kanji_is_listed_in_kanji_not_vocabulary(self, _mock_user, mock_private_items):
        private_kanji = {
            "id": "private-507f1f77bcf86cd799439011",
            "level_code": "N3",
            "character": "駐",
            "meaning": "stop, reside, station",
            "onyomi": "チュウ",
            "kunyomi": "",
            "compounds": [],
            "is_private": True
        }
        mock_private_items.side_effect = lambda user_id, kind, level: (
            [private_kanji] if kind == "kanji" else []
        )

        vocab_response = self.client.get("/api/vocab?level=N3")
        kanji_response = self.client.get("/api/kanji?level=N3")

        self.assertEqual(vocab_response.status_code, 200)
        self.assertEqual(kanji_response.status_code, 200)
        self.assertNotIn(
            "private-507f1f77bcf86cd799439011",
            [item["id"] for item in json.loads(vocab_response.data)]
        )
        self.assertIn(
            "private-507f1f77bcf86cd799439011",
            [item["id"] for item in json.loads(kanji_response.data)]
        )
        self.assertEqual(mock_private_items.call_args_list[0].args[1], "vocab")
        self.assertEqual(mock_private_items.call_args_list[1].args[1], "kanji")

    @patch("app.account_store.delete_private_study_item", return_value=True)
    @patch("app._session_user", return_value={"_id": "test-user"})
    def test_private_kanji_delete_is_scoped_to_signed_in_account(self, _mock_user, mock_delete):
        item_id = "private-507f1f77bcf86cd799439011"

        response = self.client.delete(f"/api/kanji/{item_id}")

        self.assertEqual(response.status_code, 200)
        mock_delete.assert_called_once_with("test-user", "kanji", item_id)

    @patch.dict("os.environ", {
        "JLPT_ADMIN_EMAIL": "admin@example.com",
        "JLPT_ADMIN_BOOTSTRAP_TOKEN": "private-token"
    })
    @patch("app.account_store.register_user")
    def test_initial_admin_registration_requires_bootstrap_token(self, mock_register):
        response = self.client.post("/api/auth/register", json={
            "email": "admin@example.com",
            "password": "a-long-test-password"
        })
        self.assertEqual(response.status_code, 403)
        mock_register.assert_not_called()

    @patch("app.account_store.save_speaking_refresh")
    @patch("app.ai_service.generate_study_data")
    @patch("app.account_store.reserve_speaking_refresh", return_value=True)
    @patch("app.account_store.get_today_speaking_refresh", return_value=None)
    @patch("app._session_user", return_value={"_id": "admin-user", "is_admin": True, "is_pro": False})
    def test_admin_can_refresh_speaking_without_pro_plan(
        self, _mock_user, _mock_saved, _mock_reserve, mock_generate, mock_save
    ):
        lesson = db.get_speaking_lessons("N5")[0]
        generated = {"target_text": "新しい文章です。"}
        mock_generate.return_value = generated

        response = self.client.post("/api/ai/speaking-refresh", json={
            "level": "N5",
            "lesson_id": lesson["id"]
        })

        self.assertEqual(response.status_code, 200)
        mock_save.assert_called_once_with("admin-user", lesson["id"], "N5", generated)

    @patch("app.account_store.set_pro_status", return_value={
        "id": "learner-id",
        "email": "learner@example.com",
        "is_pro": True,
        "is_admin": False
    })
    @patch("app._session_user", return_value={"_id": "admin-user", "is_admin": True})
    def test_admin_can_grant_pro_access_from_admin_api(self, _mock_user, mock_set_pro):
        response = self.client.patch(
            "/api/admin/users/learner-id/plan",
            json={"is_pro": True}
        )

        self.assertEqual(response.status_code, 200)
        self.assertTrue(json.loads(response.data)["is_pro"])
        mock_set_pro.assert_called_once_with("learner-id", True)

    @patch("app.account_store.save_speaking_refresh")
    @patch("app.ai_service.generate_study_data")
    @patch("app.account_store.reserve_speaking_refresh", return_value=True)
    @patch("app.account_store.get_today_speaking_refresh", return_value=None)
    @patch("app._session_user", return_value={"_id": "test-user", "is_pro": True})
    def test_pro_speaking_refresh_is_saved_to_user_daily_record(
        self, _mock_user, _mock_saved, _mock_reserve, mock_generate, mock_save
    ):
        lesson = db.get_speaking_lessons("N5")[0]
        generated = {
            "target_text": "新しい文章です。",
            "furigana": [
                {"text": "新しい", "reading": "あたらしい"},
                {"text": "文章", "reading": "ぶんしょう"},
                {"text": "です。", "reading": ""}
            ],
            "english_translation": "This is a new passage.",
            "vocabulary_notes": ["文章", "新しい", "です"]
        }
        mock_generate.return_value = generated
        response = self.client.post("/api/ai/speaking-refresh", json={
            "level": "N5",
            "lesson_id": lesson["id"]
        })
        self.assertEqual(response.status_code, 200)
        self.assertEqual(json.loads(response.data)["data"], generated)
        mock_generate.assert_called_once_with("speaking", {
            "level": "N5",
            "title": lesson["title"],
            "target_text": lesson["target_text"]
        })
        mock_save.assert_called_once_with("test-user", lesson["id"], "N5", generated)

    @patch("app.account_store.save_speaking_refresh")
    @patch("app.ai_service.generate_study_data")
    @patch("app.account_store.reserve_speaking_refresh")
    @patch("app.account_store.get_today_speaking_refresh")
    @patch("app._session_user", return_value={"_id": "test-user", "is_pro": True})
    def test_legacy_speaking_refresh_can_be_upgraded_with_furigana(
        self, _mock_user, mock_saved, mock_reserve, mock_generate, mock_save
    ):
        lesson = db.get_speaking_lessons("N5")[0]
        mock_saved.return_value = {
            "lesson_id": lesson["id"],
            "level": "N5",
            "data": {"target_text": "Old paragraph without readings."}
        }
        generated = {
            "target_text": "新しい文章です。",
            "furigana": [{"text": "新しい文章です。", "reading": "あたらしいぶんしょうです。"}],
            "english_translation": "This is a new passage.",
            "vocabulary_notes": ["文章", "新しい", "です"]
        }
        mock_generate.return_value = generated

        response = self.client.post("/api/ai/speaking-refresh", json={
            "level": "N5",
            "lesson_id": lesson["id"]
        })

        self.assertEqual(response.status_code, 200)
        self.assertEqual(json.loads(response.data)["data"], generated)
        mock_reserve.assert_not_called()
        mock_save.assert_called_once_with("test-user", lesson["id"], "N5", generated)

    @patch("app.account_store.get_today_speaking_refresh")
    @patch("app._session_user", return_value={"_id": "test-user", "is_pro": True})
    def test_legacy_speaking_refresh_is_offered_again_for_furigana_upgrade(self, _mock_user, mock_saved):
        lesson = db.get_speaking_lessons("N5")[0]
        mock_saved.return_value = {
            "lesson_id": lesson["id"],
            "level": "N5",
            "data": {"target_text": "Old paragraph without readings."}
        }

        response = self.client.get(
            f"/api/ai/speaking-refresh?level=N5&lesson_id={lesson['id']}"
        )

        self.assertEqual(response.status_code, 200)
        self.assertEqual(json.loads(response.data), {"data": None, "used_today": False})

    @patch("app.ai_service.generate_study_data")
    @patch("app.account_store.get_today_speaking_refresh", return_value={
        "lesson_id": 999,
        "level": "N5",
        "data": {"target_text": "Already refreshed."}
    })
    @patch("app._session_user", return_value={"_id": "test-user", "is_pro": True})
    def test_speaking_ai_refresh_is_limited_to_once_per_day(self, _mock_user, _mock_saved, mock_generate):
        response = self.client.post(
            "/api/ai/speaking-refresh",
            json={"level": "N5", "lesson_id": 1}
        )
        self.assertEqual(response.status_code, 429)
        self.assertEqual(json.loads(response.data)["code"], "daily_limit_reached")
        mock_generate.assert_not_called()

if __name__ == '__main__':
    unittest.main()
