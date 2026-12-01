import unittest
import json
from app import app
import database as db
from seed_data import SEED_GRAMMAR

class JapaneseStudyAppTests(unittest.TestCase):
    def setUp(self):
        self.client = app.test_client()

    def test_homepage(self):
        response = self.client.get('/')
        self.assertEqual(response.status_code, 200)
        self.assertIn(b"Nihongo Dojo", response.data)
        self.assertIn(b"Speaking Lab", response.data)
        self.assertIn(b"Export PDF", response.data)
        self.assertIn(b"html2pdf", response.data)
        self.assertIn(b"filter-btn-vocab-learned", response.data)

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

if __name__ == '__main__':
    unittest.main()
