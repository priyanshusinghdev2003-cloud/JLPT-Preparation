import json
import re
from html import unescape
from urllib.error import HTTPError, URLError
from urllib.parse import parse_qs, quote, urlencode, urlparse
from urllib.request import Request, urlopen

import pykakasi


YOUTUBE_SCOPE = "https://www.googleapis.com/auth/youtube.force-ssl"
MAX_CAPTION_BYTES = 2_000_000
MAX_TRANSCRIPT_CHARACTERS = 30_000
_VIDEO_ID_PATTERN = re.compile(r"^[A-Za-z0-9_-]{11}$")
_TIMESTAMP_PATTERN = re.compile(
    r"(?:(?P<hours>\d{2,}):)?(?P<minutes>\d{2}):"
    r"(?P<seconds>\d{2})[.,](?P<milliseconds>\d{3})"
)


class YouTubeServiceError(Exception):
    pass


class TranscriptNotFoundError(YouTubeServiceError):
    pass


def extract_video_id(video_url):
    if not isinstance(video_url, str) or len(video_url) > 2048:
        raise ValueError("Paste a valid YouTube video link.")
    parsed = urlparse(video_url.strip())
    hostname = (parsed.hostname or "").lower()
    if (
        parsed.scheme not in ("http", "https")
        or parsed.username
        or parsed.password
        or hostname not in (
            "youtube.com",
            "www.youtube.com",
            "m.youtube.com",
            "youtu.be",
            "www.youtube-nocookie.com"
        )
    ):
        raise ValueError("Paste a valid YouTube video link.")

    video_id = ""
    path_parts = [part for part in parsed.path.split("/") if part]
    if hostname == "youtu.be":
        video_id = path_parts[0] if path_parts else ""
    elif parsed.path == "/watch":
        video_id = parse_qs(parsed.query).get("v", [""])[0]
    elif len(path_parts) == 2 and path_parts[0] in ("embed", "shorts", "live"):
        video_id = path_parts[1]

    if not _VIDEO_ID_PATTERN.fullmatch(video_id):
        raise ValueError("Paste a valid YouTube video link.")
    return video_id


def build_authorization_url(client_id, redirect_uri, state):
    parameters = {
        "client_id": client_id,
        "redirect_uri": redirect_uri,
        "response_type": "code",
        "scope": YOUTUBE_SCOPE,
        "state": state,
        "access_type": "online",
        "include_granted_scopes": "true"
    }
    return "https://accounts.google.com/o/oauth2/v2/auth?" + urlencode(parameters)


def exchange_authorization_code(code, client_id, client_secret, redirect_uri):
    payload = urlencode({
        "code": code,
        "client_id": client_id,
        "client_secret": client_secret,
        "redirect_uri": redirect_uri,
        "grant_type": "authorization_code"
    }).encode("utf-8")
    request = Request(
        "https://oauth2.googleapis.com/token",
        data=payload,
        headers={"Content-Type": "application/x-www-form-urlencoded"},
        method="POST"
    )
    response = _request_json(request)
    access_token = response.get("access_token")
    if not isinstance(access_token, str) or not access_token:
        raise YouTubeServiceError("Google did not return an access token.")
    return access_token


def _read_error_message(error):
    try:
        body = error.read(2048)
    finally:
        error.close()
    try:
        parsed = json.loads(body.decode("utf-8"))
    except (UnicodeDecodeError, json.JSONDecodeError):
        return None

    if not isinstance(parsed, dict):
        return None
    details = parsed.get("error")
    if isinstance(details, dict):
        message = details.get("message") or details.get("error_description")
        if isinstance(message, str):
            return message.strip()[:300]
    return None


def _request_json(request, provider="YouTube or Google"):
    try:
        with urlopen(request, timeout=20) as response:
            result = json.loads(response.read().decode("utf-8"))
            if not isinstance(result, dict):
                raise YouTubeServiceError(f"{provider} returned an invalid response.")
            return result
    except HTTPError as exc:
        message = _read_error_message(exc)
        if message:
            raise YouTubeServiceError(
                f"{provider} returned HTTP {exc.code}: {message}"
            ) from exc
        raise YouTubeServiceError(f"{provider} returned HTTP {exc.code}.") from exc
    except (URLError, TimeoutError) as exc:
        raise YouTubeServiceError(f"Could not reach {provider}.") from exc
    except (UnicodeDecodeError, json.JSONDecodeError) as exc:
        raise YouTubeServiceError(f"{provider} returned invalid JSON.") from exc


def _request_caption(request):
    try:
        with urlopen(request, timeout=30) as response:
            content = response.read(MAX_CAPTION_BYTES + 1)
    except HTTPError as exc:
        message = _read_error_message(exc)
        if message:
            raise YouTubeServiceError(
                f"YouTube could not download captions (HTTP {exc.code}): {message}"
            ) from exc
        raise YouTubeServiceError(
            f"YouTube could not download captions (HTTP {exc.code})."
        ) from exc
    except (URLError, TimeoutError) as exc:
        raise YouTubeServiceError("Could not download captions from YouTube.") from exc

    if len(content) > MAX_CAPTION_BYTES:
        raise YouTubeServiceError("This video's caption file is too large to import.")
    try:
        return content.decode("utf-8-sig")
    except UnicodeDecodeError as exc:
        raise YouTubeServiceError("YouTube returned unreadable captions.") from exc


def _timestamp_seconds(value):
    match = _TIMESTAMP_PATTERN.fullmatch(value.strip())
    if not match:
        return None
    hours = int(match.group("hours") or 0)
    minutes = int(match.group("minutes"))
    seconds = int(match.group("seconds"))
    milliseconds = int(match.group("milliseconds"))
    return hours * 3600 + minutes * 60 + seconds + milliseconds / 1000


def parse_vtt(vtt_text):
    captions = []
    for block in re.split(r"\n\s*\n", vtt_text.replace("\r\n", "\n").replace("\r", "\n")):
        lines = [line.strip() for line in block.split("\n") if line.strip()]
        timing_index = next(
            (index for index, line in enumerate(lines) if "-->" in line),
            None
        )
        if timing_index is None:
            continue

        start_text, end_text = lines[timing_index].split("-->", 1)
        end_text = end_text.split()[0]
        start = _timestamp_seconds(start_text)
        end = _timestamp_seconds(end_text)
        if start is None or end is None or end <= start:
            continue

        text = " ".join(lines[timing_index + 1:])
        text = re.sub(r"<br\s*/?>", " ", text, flags=re.IGNORECASE)
        text = unescape(re.sub(r"<[^>]*>", "", text)).strip()
        if text:
            captions.append({"start": start, "end": end, "text": text})
    return captions


def _add_furigana(caption, converter):
    caption["tokens"] = [
        {"text": token["orig"], "reading": token["hira"]}
        for token in converter.convert(caption["text"])
        if token.get("orig")
    ]
    return caption


def fetch_japanese_transcript(video_id, access_token):
    query = urlencode({"part": "snippet", "videoId": video_id})
    request = Request(
        f"https://youtube.googleapis.com/youtube/v3/captions?{query}",
        headers={"Authorization": f"Bearer {access_token}"}
    )
    result = _request_json(request)
    tracks = result.get("items", [])
    if not isinstance(tracks, list):
        raise YouTubeServiceError("YouTube returned an invalid caption-track list.")
    japanese_tracks = [
        track for track in tracks
        if isinstance(track, dict)
        and isinstance(track.get("snippet"), dict)
        and str(track["snippet"].get("language", "")).lower().startswith("ja")
        and track["snippet"].get("status") in (None, "serving")
    ]
    if not japanese_tracks:
        raise TranscriptNotFoundError("Japanese transcript not found for this video.")

    caption_id = japanese_tracks[0].get("id")
    if not isinstance(caption_id, str) or not caption_id:
        raise YouTubeServiceError("YouTube returned an invalid Japanese caption track.")
    download_request = Request(
        f"https://youtube.googleapis.com/youtube/v3/captions/"
        f"{quote(caption_id, safe='')}?tfmt=vtt",
        headers={"Authorization": f"Bearer {access_token}"}
    )
    captions = parse_vtt(_request_caption(download_request))
    if not captions:
        raise TranscriptNotFoundError("Japanese transcript not found for this video.")
    if sum(len(caption["text"]) for caption in captions) > MAX_TRANSCRIPT_CHARACTERS:
        raise YouTubeServiceError(
            "This transcript is too long to import. Try a shorter video."
        )

    converter = pykakasi.kakasi()
    return [_add_furigana(caption, converter) for caption in captions]


def lookup_jisho_word(word):
    if not isinstance(word, str) or not word.strip() or len(word) > 100:
        raise ValueError("Choose a valid Japanese word.")
    word = word.strip()
    query = urlencode({"keyword": word})
    request = Request(
        f"https://jisho.org/api/v1/search/words?{query}",
        headers={"User-Agent": "NihongoDojo Japanese study app"}
    )
    result = _request_json(request, "Jisho")
    metadata = result.get("meta")
    if not isinstance(metadata, dict) or metadata.get("status") != 200:
        raise YouTubeServiceError("Jisho could not look up this word right now.")

    entries = []
    data = result.get("data", [])
    if not isinstance(data, list):
        return []
    for entry in data[:5]:
        if not isinstance(entry, dict):
            continue
        japanese_forms = entry.get("japanese", [])
        if not isinstance(japanese_forms, list) or not japanese_forms:
            continue
        japanese_forms = [form for form in japanese_forms if isinstance(form, dict)]
        if not japanese_forms:
            continue
        exact_form = next(
            (
                form for form in japanese_forms
                if form.get("word") == word or form.get("reading") == word
            ),
            japanese_forms[0]
        )
        senses = entry.get("senses", [])
        if not isinstance(senses, list):
            continue
        definitions = [
            definition
            for sense in senses
            if isinstance(sense, dict)
            for definition in sense.get("english_definitions", [])
            if isinstance(definition, str) and definition.strip()
        ]
        if not definitions:
            continue
        jlpt_tags = entry.get("jlpt", [])
        if not isinstance(jlpt_tags, list):
            jlpt_tags = []
        levels = sorted({
            tag.upper().replace("JLPT-", "JLPT ")
            for tag in jlpt_tags
            if isinstance(tag, str) and tag.lower().startswith("jlpt-")
        })
        display_word = exact_form.get("word") or exact_form.get("reading") or entry.get("slug")
        if not isinstance(display_word, str):
            continue
        reading = exact_form.get("reading") or display_word
        entries.append({
            "word": display_word,
            "reading": reading,
            "meanings": list(dict.fromkeys(definitions))[:5],
            "jlpt_levels": levels,
            "jisho_url": f"https://jisho.org/search/{quote(display_word, safe='')}"
        })
    return entries
