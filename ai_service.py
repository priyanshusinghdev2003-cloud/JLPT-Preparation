import json
import os
from urllib.error import HTTPError, URLError
from urllib.parse import quote
from urllib.request import Request, urlopen


class AIServiceError(Exception):
    pass


def _prompt_for(kind, data):
    level = data.get("level", "N5")
    if not isinstance(level, str) or len(level) > 20:
        raise ValueError("Enter a valid JLPT level.")
    level = level.strip()
    if kind == "vocab":
        word = data.get("word", "")
        if not isinstance(word, str):
            raise ValueError("Enter a Japanese vocabulary word first.")
        word = word.strip()
        if not word or len(word) > 100:
            raise ValueError("Enter a Japanese vocabulary word (up to 100 characters) first.")
        level_context = (
            "General Japanese vocabulary; do not restrict the word to a JLPT level."
            if data.get("level_independent") is True
            else f"Level: {level}."
        )
        return (
            "Create Japanese vocabulary study data. Return JSON with keys word, reading, meaning, sentences. "
            "Return one JSON object, not an array. Copy word exactly from the input. "
            "Provide a kana reading, concise English meaning, and 2 or 3 example sentences. "
            "Each sentence must contain japanese, reading, and english string fields. "
            f"{level_context} Word: {json.dumps(word, ensure_ascii=False)}"
        )
    if kind == "kanji":
        character = data.get("character", "")
        if not isinstance(character, str):
            raise ValueError("Enter a kanji character first.")
        character = character.strip()
        if not character or len(character) > 8:
            raise ValueError("Enter a kanji character first.")
        return (
            "Create JLPT kanji study data. Return JSON with keys character, onyomi, kunyomi, meaning, compounds. "
            "Return one JSON object, not an array. Copy character exactly from the input. "
            "Provide onyomi and kunyomi as strings; use an empty string "
            "when that reading type does not exist. Provide meaning in concise English and 2 or 3 compounds. "
            "Each compound must contain word, reading, meaning, sentence, and sentence_en string fields. "
            f"Level: {level}. Kanji: {json.dumps(character, ensure_ascii=False)}"
        )
    if kind == "grammar":
        title = data.get("title", "")
        if not isinstance(title, str):
            raise ValueError("Enter a grammar point first.")
        title = title.strip()
        if not title or len(title) > 160:
            raise ValueError("Enter a grammar point (up to 160 characters) first.")
        return (
            "Create JLPT grammar study data. Return JSON with keys title, structure, meaning, sentences. "
            "Return one JSON object, not an array. Copy title exactly from the input. "
            "Provide 2 to 5 example sentences. Each sentence must contain japanese, reading, and english string fields. "
            f"Level: {level}. Grammar point: {json.dumps(title, ensure_ascii=False)}"
        )
    if kind == "speaking":
        title = data.get("title", "")
        source = data.get("target_text", "")
        if not isinstance(title, str) or not isinstance(source, str):
            raise ValueError("The speaking topic and paragraph must be text.")
        title = title.strip()[:160]
        source = source.strip()
        if len(source) > 2000:
            raise ValueError("The current paragraph must be 2000 characters or fewer.")
        return (
            "Write a fresh Japanese reading-practice paragraph for a JLPT learner. Return JSON with keys "
            "title, target_text, furigana, english_translation, vocabulary_notes. Return one JSON object, not an array. "
            "Copy title exactly from the topic. target_text must be natural Japanese, about 3 to 5 sentences. "
            "The furigana value must be an array of objects with text and reading string fields. Concatenating "
            "all text values must reproduce target_text exactly. Put each kanji word or phrase in its own object "
            "with its correct hiragana reading; use an empty reading for kana-only text and punctuation. "
            "Do not include HTML or markdown. vocabulary_notes must be an array of 3 to 6 short Japanese items. "
            "Keep the title topic and vary the source paragraph rather than "
            "translating it literally. "
            f"JLPT level: {level.upper()}. Use vocabulary, kanji, and grammar from this level or easier only; "
            "N5 is the easiest and N1 is the most advanced. Do not use material from a harder JLPT level. "
            f"Topic: {json.dumps(title, ensure_ascii=False)}. "
            f"Existing paragraph to vary: {json.dumps(source, ensure_ascii=False)}"
        )
    if kind == "reading":
        return (
            "Create one original JLPT Japanese reading-comprehension test. Return exactly one JSON object "
            "with keys title, passage, questions. The passage must be natural Japanese, approximately 550 to "
            "900 Japanese characters, split into 3 to 5 paragraphs with newline characters. Create exactly "
            "8 questions in Japanese about information explicitly present in the passage. Each question must "
            "have keys question, options, answer_index, and explanation. Include the correct answer in this "
            "same response: answer_index is the zero-based position of the correct option. options must "
            "contain exactly 4 distinct Japanese strings, with exactly one correct choice. Make distractors "
            "plausible but clearly incorrect from the passage. Explanations should briefly cite the relevant "
            "passage detail in Japanese. Do not include markdown or extra keys. "
            f"Use only vocabulary, kanji, and grammar at JLPT {level.upper()} level or easier; N5 is the easiest "
            "and N1 is the most advanced. "
            f"JLPT level: {level.upper()}."
        )
    raise ValueError("Unsupported AI assist type.")


def _validate_result(kind, result):
    if isinstance(result, list):
        if len(result) != 1 or not isinstance(result[0], dict):
            raise AIServiceError("The AI provider returned an invalid response.")
        result = result[0]
    if not isinstance(result, dict):
        raise AIServiceError("The AI provider returned an invalid response.")
    if kind in ("vocab", "grammar") and isinstance(result.get("sentences"), list):
        for sentence in result["sentences"]:
            if isinstance(sentence, dict) and "english" not in sentence:
                sentence["english"] = sentence.get("meaning")
    if kind == "reading":
        required = ("title", "passage")
        questions = result.get("questions")
    elif kind == "vocab":
        required = ("reading", "meaning")
        sentences = result.get("sentences")
        minimum, maximum = 2, 3
    elif kind == "kanji":
        required = ("meaning",)
        sentences = result.get("compounds")
        minimum, maximum = 2, 3
    elif kind == "grammar":
        required = ("structure", "meaning")
        sentences = result.get("sentences")
        minimum, maximum = 2, 5
    else:
        required = ("target_text", "english_translation")
        sentences = result.get("vocabulary_notes")
        minimum, maximum = 3, 6

    max_lengths = {
        "reading": 200,
        "meaning": 500,
        "onyomi": 200,
        "kunyomi": 200,
        "structure": 300,
        "target_text": 2000,
        "title": 160,
        "passage": 3000,
        "english_translation": 4000
    }
    if any(
        not isinstance(result.get(key), str)
        or not result[key].strip()
        or len(result[key]) > max_lengths.get(key, 500)
        for key in required
    ):
        raise AIServiceError("The AI provider returned incomplete study details.")
    if kind == "reading":
        if len(result["passage"]) < 350 or not isinstance(questions, list) or len(questions) != 8:
            raise AIServiceError("The AI provider returned an invalid reading test.")
        for item in questions:
            if not isinstance(item, dict):
                raise AIServiceError("The AI provider returned an invalid reading question.")
            prompt = item.get("question")
            options = item.get("options")
            answer_index = item.get("answer_index")
            explanation = item.get("explanation")
            if (
                not isinstance(prompt, str)
                or not prompt.strip()
                or len(prompt) > 500
                or not isinstance(options, list)
                or len(options) != 4
                or any(not isinstance(option, str) or not option.strip() or len(option) > 300 for option in options)
                or len(set(options)) != 4
                or not isinstance(answer_index, int)
                or isinstance(answer_index, bool)
                or not 0 <= answer_index < 4
                or not isinstance(explanation, str)
                or not explanation.strip()
                or len(explanation) > 1000
            ):
                raise AIServiceError("The AI provider returned an invalid reading question.")
        return result
    if kind == "kanji":
        for key in ("onyomi", "kunyomi"):
            reading = result.get(key, "")
            if reading is None:
                reading = ""
            if not isinstance(reading, str) or len(reading) > 200:
                raise AIServiceError("The AI provider returned invalid kanji readings.")
            result[key] = reading.strip()
    if kind == "speaking":
        if (
            not isinstance(sentences, list)
            or not minimum <= len(sentences) <= maximum
            or any(not isinstance(item, str) or not item.strip() or len(item) > 100 for item in sentences)
        ):
            raise AIServiceError("The AI provider returned invalid speaking vocabulary.")
        furigana = result.get("furigana")
        if not isinstance(furigana, list) or not 1 <= len(furigana) <= 500:
            raise AIServiceError("The AI provider returned invalid speaking furigana.")
        furigana_text = []
        for segment in furigana:
            if not isinstance(segment, dict):
                raise AIServiceError("The AI provider returned invalid speaking furigana.")
            text = segment.get("text")
            reading = segment.get("reading", "")
            if (
                not isinstance(text, str)
                or not text
                or len(text) > 100
                or not isinstance(reading, str)
                or len(reading) > 100
            ):
                raise AIServiceError("The AI provider returned invalid speaking furigana.")
            furigana_text.append(text)
            segment["reading"] = reading
        if "".join(furigana_text) != result["target_text"]:
            raise AIServiceError("The AI provider returned furigana that does not match the paragraph.")
    else:
        if not isinstance(sentences, list) or not minimum <= len(sentences) <= maximum:
            raise AIServiceError("The AI provider returned an invalid number of examples.")
        sentence_keys = (
            ("japanese", "reading", "english")
            if kind in ("vocab", "grammar")
            else ("word", "reading", "meaning", "sentence", "sentence_en")
        )
        for sentence in sentences:
            if not isinstance(sentence, dict) or any(
                not isinstance(sentence.get(key), str)
                or not sentence[key].strip()
                or len(sentence[key]) > 1000
                for key in sentence_keys
            ):
                raise AIServiceError("The AI provider returned incomplete examples.")
    return result


def generate_study_data(kind, data):
    api_key = os.environ.get("GEMINI_API_KEY")
    if not api_key:
        raise AIServiceError("AI is not configured. Set GEMINI_API_KEY to enable Gemini AI assist.")
    prompt = _prompt_for(kind, data)
    model = os.environ.get("GEMINI_MODEL", "gemini-2.5-flash")
    url = (
        "https://generativelanguage.googleapis.com/v1beta/models/"
        f"{quote(model, safe='')}:generateContent"
    )
    payload = {
        "contents": [{"parts": [{"text": prompt}]}],
        "generationConfig": {"responseMimeType": "application/json"}
    }
    request = Request(
        url,
        data=json.dumps(payload, ensure_ascii=False).encode("utf-8"),
        headers={"Content-Type": "application/json", "X-Goog-Api-Key": api_key},
        method="POST"
    )
    try:
        with urlopen(request, timeout=30) as response:
            response_data = json.loads(response.read().decode("utf-8"))
    except HTTPError as exc:
        try:
            error_body = exc.read(2048)
        finally:
            exc.close()
        try:
            error_response = json.loads(error_body.decode("utf-8"))
            provider_message = error_response.get("error", {}).get("message")
        except (AttributeError, UnicodeDecodeError, json.JSONDecodeError):
            provider_message = None
        message = f"Gemini request failed (HTTP {exc.code})"
        if isinstance(provider_message, str) and provider_message.strip():
            message += f": {provider_message.strip()[:300]}"
        raise AIServiceError(f"{message}.") from exc
    except (URLError, TimeoutError) as exc:
        raise AIServiceError("Could not reach the Gemini AI service.") from exc
    except (UnicodeDecodeError, json.JSONDecodeError) as exc:
        raise AIServiceError("The Gemini AI service returned an unreadable response.") from exc

    try:
        text = response_data["candidates"][0]["content"]["parts"][0]["text"]
        result = json.loads(text)
        if kind != "reading":
            print(f"Gemini AI returned: {json.dumps(result, ensure_ascii=False)}")
    except (KeyError, IndexError, TypeError, json.JSONDecodeError) as exc:
        raise AIServiceError("The Gemini AI service did not return valid JSON study data.") from exc
    result = _validate_result(kind, result)
    source_fields = {
        "vocab": "word",
        "kanji": "character",
        "grammar": "title",
        "speaking": "title",
        "reading": "level"
    }
    source_field = source_fields[kind]
    source_value = data.get(source_field)
    if isinstance(source_value, str):
        result[source_field] = source_value.strip()
    if kind == "speaking":
        level = data.get("level", "N5")
        result["level"] = level.strip().upper() if isinstance(level, str) else "N5"
    elif kind == "reading":
        level = data.get("level", "N5")
        result["level"] = level.strip().upper() if isinstance(level, str) else "N5"
    return result
