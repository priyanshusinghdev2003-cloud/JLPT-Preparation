import os
import re
import unicodedata
from flask import Flask, render_template, request, jsonify
import database as db

app = Flask(__name__)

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
    return render_template("index.html")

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
    return jsonify(items)

@app.route("/api/vocab/<int:item_id>", methods=["DELETE"])
def delete_vocab_endpoint(item_id):
    db.delete_vocabulary(item_id)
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
    return jsonify(items)

@app.route("/api/kanji/<int:item_id>", methods=["DELETE"])
def delete_kanji_endpoint(item_id):
    db.delete_kanji(item_id)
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
