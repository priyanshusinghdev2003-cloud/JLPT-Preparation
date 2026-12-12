import sqlite3
import json
import os
import random
from seed_data import SEED_LEVELS, SEED_VOCABULARY, SEED_KANJI, SEED_GRAMMAR, SEED_SPEAKING

if os.environ.get("VERCEL"):
    DB_PATH = "/tmp/jlpt.db"
else:
    DB_PATH = os.path.join(os.path.dirname(__file__), "jlpt.db")

def get_connection():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS schema_migrations (
        name TEXT PRIMARY KEY
    );
    """)

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS levels (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        code TEXT UNIQUE NOT NULL,
        title TEXT NOT NULL,
        description TEXT
    );
    """)

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS vocabulary (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        level_id INTEGER NOT NULL,
        word TEXT NOT NULL,
        reading TEXT NOT NULL,
        meaning TEXT NOT NULL,
        sentences TEXT NOT NULL,
        FOREIGN KEY (level_id) REFERENCES levels(id) ON DELETE CASCADE
    );
    """)

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS kanji (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        level_id INTEGER NOT NULL,
        character TEXT NOT NULL,
        onyomi TEXT NOT NULL,
        kunyomi TEXT NOT NULL,
        meaning TEXT NOT NULL,
        compounds TEXT NOT NULL,
        FOREIGN KEY (level_id) REFERENCES levels(id) ON DELETE CASCADE
    );
    """)

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS grammar (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        level_id INTEGER NOT NULL,
        title TEXT NOT NULL,
        structure TEXT NOT NULL,
        meaning TEXT NOT NULL,
        sentences TEXT NOT NULL,
        FOREIGN KEY (level_id) REFERENCES levels(id) ON DELETE CASCADE
    );
    """)

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS speaking_lessons (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        level_id INTEGER NOT NULL,
        title TEXT NOT NULL,
        target_text TEXT NOT NULL,
        furigana_text TEXT NOT NULL,
        english_translation TEXT NOT NULL,
        vocabulary_notes TEXT NOT NULL,
        FOREIGN KEY (level_id) REFERENCES levels(id) ON DELETE CASCADE
    );
    """)

    conn.commit()

    # Check if empty, then seed
    cursor.execute("SELECT COUNT(*) FROM levels")
    count = cursor.fetchone()[0]
    if count == 0:
        seed_initial_data(conn)
    remove_legacy_n3_vocabulary(conn)
    sync_n4_grammar(conn)

    conn.close()

def remove_legacy_n3_vocabulary(conn):
    migration_name = "remove_legacy_n3_vocabulary_seed"
    migrated = conn.execute(
        "SELECT 1 FROM schema_migrations WHERE name = ?",
        (migration_name,)
    ).fetchone()
    if migrated:
        return

    level = conn.execute("SELECT id FROM levels WHERE code = 'N3'").fetchone()
    if level:
        legacy_items = (
            ("解決する", "かいけつする", "to solve; to resolve (a problem)"),
            ("影響", "えいきょう", "influence; effect"),
            ("集中する", "しゅうちゅうする", "to concentrate; to focus"),
        )
        conn.executemany(
            "DELETE FROM vocabulary WHERE level_id = ? AND word = ? AND reading = ? AND meaning = ?",
            [(level["id"], *item) for item in legacy_items]
        )

    conn.execute(
        "INSERT INTO schema_migrations (name) VALUES (?)",
        (migration_name,)
    )
    conn.commit()

def sync_n4_grammar(conn):
    level = conn.execute("SELECT id FROM levels WHERE code = 'N4'").fetchone()
    if not level:
        return

    level_id = level["id"]
    cursor = conn.cursor()
    for grammar in SEED_GRAMMAR.get("N4", []):
        exists = cursor.execute(
            "SELECT 1 FROM grammar WHERE level_id = ? AND title = ?",
            (level_id, grammar["title"])
        ).fetchone()
        if exists:
            continue

        cursor.execute(
            "INSERT INTO grammar (level_id, title, structure, meaning, sentences) VALUES (?, ?, ?, ?, ?)",
            (
                level_id,
                grammar["title"],
                grammar["structure"],
                grammar["meaning"],
                json.dumps(grammar["sentences"], ensure_ascii=False)
            )
        )

    conn.commit()

def seed_initial_data(conn):
    cursor = conn.cursor()
    for lvl in SEED_LEVELS:
        cursor.execute(
            "INSERT INTO levels (code, title, description) VALUES (?, ?, ?)",
            (lvl["code"], lvl["title"], lvl["description"])
        )
        lvl_id = cursor.lastrowid
        code = lvl["code"]

        # Vocab
        if code in SEED_VOCABULARY:
            for v in SEED_VOCABULARY[code]:
                cursor.execute(
                    "INSERT INTO vocabulary (level_id, word, reading, meaning, sentences) VALUES (?, ?, ?, ?, ?)",
                    (lvl_id, v["word"], v["reading"], v["meaning"], json.dumps(v["sentences"], ensure_ascii=False))
                )

        # Kanji
        if code in SEED_KANJI:
            for k in SEED_KANJI[code]:
                cursor.execute(
                    "INSERT INTO kanji (level_id, character, onyomi, kunyomi, meaning, compounds) VALUES (?, ?, ?, ?, ?, ?)",
                    (lvl_id, k["character"], k["onyomi"], k["kunyomi"], k["meaning"], json.dumps(k["compounds"], ensure_ascii=False))
                )

        # Grammar
        if code in SEED_GRAMMAR:
            for g in SEED_GRAMMAR[code]:
                cursor.execute(
                    "INSERT INTO grammar (level_id, title, structure, meaning, sentences) VALUES (?, ?, ?, ?, ?)",
                    (lvl_id, g["title"], g["structure"], g["meaning"], json.dumps(g["sentences"], ensure_ascii=False))
                )

        # Speaking
        if code in SEED_SPEAKING:
            for s in SEED_SPEAKING[code]:
                cursor.execute(
                    "INSERT INTO speaking_lessons (level_id, title, target_text, furigana_text, english_translation, vocabulary_notes) VALUES (?, ?, ?, ?, ?, ?)",
                    (lvl_id, s["title"], s["target_text"], s["furigana_text"], s["english_translation"], json.dumps(s.get("vocabulary_notes", []), ensure_ascii=False))
                )

    conn.commit()

# --- Level CRUD ---
def get_all_levels():
    conn = get_connection()
    rows = conn.execute("SELECT * FROM levels ORDER BY id ASC").fetchall()
    levels = [dict(r) for r in rows]
    # Add item counts
    for lvl in levels:
        lid = lvl["id"]
        lvl["vocab_count"] = conn.execute("SELECT COUNT(*) FROM vocabulary WHERE level_id = ?", (lid,)).fetchone()[0]
        lvl["kanji_count"] = conn.execute("SELECT COUNT(*) FROM kanji WHERE level_id = ?", (lid,)).fetchone()[0]
        lvl["grammar_count"] = conn.execute("SELECT COUNT(*) FROM grammar WHERE level_id = ?", (lid,)).fetchone()[0]
        lvl["speaking_count"] = conn.execute("SELECT COUNT(*) FROM speaking_lessons WHERE level_id = ?", (lid,)).fetchone()[0]
    conn.close()
    return levels

def get_level_by_code(code):
    conn = get_connection()
    row = conn.execute("SELECT * FROM levels WHERE code = ?", (code.upper(),)).fetchone()
    conn.close()
    return dict(row) if row else None

def create_level(code, title, description=""):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO levels (code, title, description) VALUES (?, ?, ?)",
        (code.upper().strip(), title.strip(), description.strip())
    )
    new_id = cursor.lastrowid
    conn.commit()
    conn.close()
    return new_id

# --- Vocabulary CRUD ---
def get_vocabulary(level_code=None):
    conn = get_connection()
    if level_code:
        rows = conn.execute("""
            SELECT v.*, l.code as level_code 
            FROM vocabulary v 
            JOIN levels l ON v.level_id = l.id 
            WHERE l.code = ?
            ORDER BY v.id DESC
        """, (level_code.upper(),)).fetchall()
    else:
        rows = conn.execute("""
            SELECT v.*, l.code as level_code 
            FROM vocabulary v 
            JOIN levels l ON v.level_id = l.id 
            ORDER BY v.id DESC
        """).fetchall()
    conn.close()
    res = []
    for r in rows:
        d = dict(r)
        d["sentences"] = json.loads(d["sentences"])
        res.append(d)
    return res

def add_vocabulary(level_code, word, reading, meaning, sentences):
    conn = get_connection()
    lvl = conn.execute("SELECT id FROM levels WHERE code = ?", (level_code.upper(),)).fetchone()
    if not lvl:
        conn.close()
        raise ValueError(f"Level {level_code} not found")
    level_id = lvl[0]
    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO vocabulary (level_id, word, reading, meaning, sentences) VALUES (?, ?, ?, ?, ?)",
        (level_id, word.strip(), reading.strip(), meaning.strip(), json.dumps(sentences, ensure_ascii=False))
    )
    new_id = cursor.lastrowid
    conn.commit()
    conn.close()
    return new_id

def delete_vocabulary(vocab_id):
    conn = get_connection()
    conn.execute("DELETE FROM vocabulary WHERE id = ?", (vocab_id,))
    conn.commit()
    conn.close()

# --- Kanji CRUD ---
def get_kanji(level_code=None):
    conn = get_connection()
    if level_code:
        rows = conn.execute("""
            SELECT k.*, l.code as level_code 
            FROM kanji k 
            JOIN levels l ON k.level_id = l.id 
            WHERE l.code = ?
            ORDER BY k.id DESC
        """, (level_code.upper(),)).fetchall()
    else:
        rows = conn.execute("""
            SELECT k.*, l.code as level_code 
            FROM kanji k 
            JOIN levels l ON k.level_id = l.id 
            ORDER BY k.id DESC
        """).fetchall()
    conn.close()
    res = []
    for r in rows:
        d = dict(r)
        d["compounds"] = json.loads(d["compounds"])
        res.append(d)
    return res

def add_kanji(level_code, character, onyomi, kunyomi, meaning, compounds):
    conn = get_connection()
    lvl = conn.execute("SELECT id FROM levels WHERE code = ?", (level_code.upper(),)).fetchone()
    if not lvl:
        conn.close()
        raise ValueError(f"Level {level_code} not found")
    level_id = lvl[0]
    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO kanji (level_id, character, onyomi, kunyomi, meaning, compounds) VALUES (?, ?, ?, ?, ?, ?)",
        (level_id, character.strip(), onyomi.strip(), kunyomi.strip(), meaning.strip(), json.dumps(compounds, ensure_ascii=False))
    )
    new_id = cursor.lastrowid
    conn.commit()
    conn.close()
    return new_id

def delete_kanji(kanji_id):
    conn = get_connection()
    conn.execute("DELETE FROM kanji WHERE id = ?", (kanji_id,))
    conn.commit()
    conn.close()

# --- Grammar CRUD ---
def get_grammar(level_code=None):
    conn = get_connection()
    if level_code:
        rows = conn.execute("""
            SELECT g.*, l.code as level_code 
            FROM grammar g 
            JOIN levels l ON g.level_id = l.id 
            WHERE l.code = ?
            ORDER BY g.id DESC
        """, (level_code.upper(),)).fetchall()
    else:
        rows = conn.execute("""
            SELECT g.*, l.code as level_code 
            FROM grammar g 
            JOIN levels l ON g.level_id = l.id 
            ORDER BY g.id DESC
        """).fetchall()
    conn.close()
    res = []
    for r in rows:
        d = dict(r)
        d["sentences"] = json.loads(d["sentences"])
        res.append(d)
    return res

def add_grammar(level_code, title, structure, meaning, sentences):
    conn = get_connection()
    lvl = conn.execute("SELECT id FROM levels WHERE code = ?", (level_code.upper(),)).fetchone()
    if not lvl:
        conn.close()
        raise ValueError(f"Level {level_code} not found")
    level_id = lvl[0]
    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO grammar (level_id, title, structure, meaning, sentences) VALUES (?, ?, ?, ?, ?)",
        (level_id, title.strip(), structure.strip(), meaning.strip(), json.dumps(sentences, ensure_ascii=False))
    )
    new_id = cursor.lastrowid
    conn.commit()
    conn.close()
    return new_id

def delete_grammar(grammar_id):
    conn = get_connection()
    conn.execute("DELETE FROM grammar WHERE id = ?", (grammar_id,))
    conn.commit()
    conn.close()

# --- Speaking Lessons CRUD ---
def get_speaking_lessons(level_code=None):
    conn = get_connection()
    if level_code:
        rows = conn.execute("""
            SELECT s.*, l.code as level_code 
            FROM speaking_lessons s 
            JOIN levels l ON s.level_id = l.id 
            WHERE l.code = ?
            ORDER BY s.id ASC
        """, (level_code.upper(),)).fetchall()
    else:
        rows = conn.execute("""
            SELECT s.*, l.code as level_code 
            FROM speaking_lessons s 
            JOIN levels l ON s.level_id = l.id 
            ORDER BY s.id ASC
        """).fetchall()
    conn.close()
    res = []
    for r in rows:
        d = dict(r)
        d["vocabulary_notes"] = json.loads(d["vocabulary_notes"]) if d.get("vocabulary_notes") else []
        res.append(d)
    return res

def add_speaking_lesson(level_code, title, target_text, furigana_text, english_translation, vocabulary_notes=None):
    conn = get_connection()
    lvl = conn.execute("SELECT id FROM levels WHERE code = ?", (level_code.upper(),)).fetchone()
    if not lvl:
        conn.close()
        raise ValueError(f"Level {level_code} not found")
    level_id = lvl[0]
    cursor = conn.cursor()
    if not furigana_text:
        furigana_text = target_text
    cursor.execute(
        "INSERT INTO speaking_lessons (level_id, title, target_text, furigana_text, english_translation, vocabulary_notes) VALUES (?, ?, ?, ?, ?, ?)",
        (level_id, title.strip(), target_text.strip(), furigana_text.strip(), english_translation.strip(), json.dumps(vocabulary_notes or [], ensure_ascii=False))
    )
    new_id = cursor.lastrowid
    conn.commit()
    conn.close()
    return new_id

# --- Quiz / Game Generation Helpers ---
def _filter_quiz_items(items, include_ids=None, exclude_ids=None):
    if include_ids is not None:
        id_set = set(include_ids)
        return [x for x in items if x["id"] in id_set]
    if exclude_ids is not None:
        id_set = set(exclude_ids)
        return [x for x in items if x["id"] not in id_set]
    return items

def generate_vocab_quiz(
    level_code, mode="word_to_meaning", count=10, include_ids=None,
    exclude_ids=None, additional_items=None
):
    """
    mode:
    - 'word_to_meaning': Given Japanese word + reading -> choose correct English meaning
    - 'meaning_to_word': Given English meaning -> choose correct Japanese word (word + reading)
    """
    additional_items = additional_items or []
    level_items = get_vocabulary(level_code)
    level_items.extend(
        item for item in additional_items
        if item.get("level_code", "").upper() == level_code.upper()
    )
    items = _filter_quiz_items(level_items, include_ids, exclude_ids)
    # If this level has fewer than 4 items, also pull from other levels to ensure 4 options
    all_items = [*get_vocabulary(), *additional_items] if len(level_items) < 4 else level_items
    if not items:
        return []

    random.shuffle(items)
    quiz_items = items[:count]
    quiz = []

    for item in quiz_items:
        distractor_pool = [x for x in all_items if x["id"] != item["id"]]
        distractors = random.sample(distractor_pool, min(3, len(distractor_pool)))

        if mode == "word_to_meaning":
            question = f"{item['word']} ({item['reading']})"
            correct = item["meaning"]
            options = [correct] + [d["meaning"] for d in distractors]
            random.shuffle(options)
            quiz.append({
                "id": item["id"],
                "prompt": question,
                "sub_prompt": "Choose the correct English meaning:",
                "audio_text": item["word"],
                "correct_option": correct,
                "options": options,
                "explanation": f"{item['word']} ({item['reading']}) = {item['meaning']}"
            })
        else: # meaning_to_word
            question = item["meaning"]
            correct = f"{item['word']}【{item['reading']}】"
            options = [correct] + [f"{d['word']}【{d['reading']}】" for d in distractors]
            random.shuffle(options)
            quiz.append({
                "id": item["id"],
                "prompt": question,
                "sub_prompt": "Choose the correct Japanese word & reading:",
                "audio_text": item["word"],
                "correct_option": correct,
                "options": options,
                "explanation": f"{item['word']}【{item['reading']}】 = {item['meaning']}"
            })
    return quiz

def generate_kanji_quiz(level_code, count=10, include_ids=None, exclude_ids=None):
    """
    Kanji Game:
    - Given Kanji -> pick English meaning
    - Given Kanji -> pick Onyomi / Kunyomi
    - Given Meaning -> pick the Kanji
    """
    level_items = get_kanji(level_code)
    items = _filter_quiz_items(level_items, include_ids, exclude_ids)
    all_items = get_kanji() if len(level_items) < 4 else level_items
    if not items:
        return []

    random.shuffle(items)
    quiz_items = items[:count]
    quiz = []

    for item in quiz_items:
        distractor_pool = [x for x in all_items if x["id"] != item["id"]]
        distractors = random.sample(distractor_pool, min(3, len(distractor_pool)))

        quiz_type = random.choice(["kanji_to_meaning", "meaning_to_kanji", "kanji_to_readings"])
        if quiz_type == "kanji_to_meaning":
            correct = item["meaning"]
            options = [correct] + [d["meaning"] for d in distractors]
            random.shuffle(options)
            quiz.append({
                "id": item["id"],
                "prompt": item["character"],
                "sub_prompt": "What is the meaning of this Kanji?",
                "audio_text": item["character"],
                "correct_option": correct,
                "options": options,
                "explanation": f"{item['character']}: On: {item['onyomi']} | Kun: {item['kunyomi']} — {item['meaning']}"
            })
        elif quiz_type == "meaning_to_kanji":
            correct = item["character"]
            options = [correct] + [d["character"] for d in distractors]
            random.shuffle(options)
            quiz.append({
                "id": item["id"],
                "prompt": item["meaning"],
                "sub_prompt": "Which Kanji represents this meaning?",
                "audio_text": item["character"],
                "correct_option": correct,
                "options": options,
                "explanation": f"{item['character']} ({item['meaning']}): On: {item['onyomi']} | Kun: {item['kunyomi']}"
            })
        else: # readings
            correct = f"On: {item['onyomi']} / Kun: {item['kunyomi']}"
            options = [correct] + [f"On: {d['onyomi']} / Kun: {d['kunyomi']}" for d in distractors]
            random.shuffle(options)
            quiz.append({
                "id": item["id"],
                "prompt": item["character"],
                "sub_prompt": "Which are the correct Onyomi & Kunyomi readings?",
                "audio_text": item["character"],
                "correct_option": correct,
                "options": options,
                "explanation": f"{item['character']}: {item['meaning']}"
            })
    return quiz

def generate_grammar_quiz(level_code, count=10, include_ids=None, exclude_ids=None):
    level_items = get_grammar(level_code)
    items = _filter_quiz_items(level_items, include_ids, exclude_ids)
    all_items = get_grammar() if len(level_items) < 4 else level_items
    if not items:
        return []

    random.shuffle(items)
    quiz_items = items[:count]
    quiz = []

    for item in quiz_items:
        distractor_pool = [x for x in all_items if x["id"] != item["id"]]
        distractors = random.sample(distractor_pool, min(3, len(distractor_pool)))

        correct = item["meaning"]
        options = [correct] + [d["meaning"] for d in distractors]
        random.shuffle(options)

        quiz.append({
            "id": item["id"],
            "prompt": item["title"],
            "sub_prompt": f"Pattern: {item['structure']}. What is the meaning/usage?",
            "audio_text": item["title"],
            "correct_option": correct,
            "options": options,
            "explanation": f"{item['title']} ({item['structure']}) — {item['meaning']}"
        })
    return quiz
