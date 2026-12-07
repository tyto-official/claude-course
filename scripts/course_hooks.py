"""Version the course stylesheet and render video slots from data/videos.yml."""

from hashlib import sha256
from html import escape
from pathlib import Path
import re
from urllib.parse import parse_qs, urlparse

import yaml
from mkdocs.exceptions import PluginError


ROOT = Path(__file__).resolve().parents[1]
VIDEO_ID = re.compile(r"[A-Za-z0-9_-]{11}\Z")
MARKER = re.compile(r"<!-- video:(film-\d{2}) -->")
VIDEOS = {}


def on_config(config):
    stylesheet = "stylesheets/course.css"
    if stylesheet in config.extra_css:
        version = sha256((Path(config.docs_dir) / stylesheet).read_bytes()).hexdigest()[:12]
        config.extra_css = [
            f"{path}?v={version}" if path == stylesheet else path for path in config.extra_css
        ]
    return config


def youtube_id(value):
    if not isinstance(value, str):
        raise PluginError("YouTube-värdet måste vara en länk, ett video-id eller null.")
    value = value.strip()
    if VIDEO_ID.fullmatch(value):
        return value
    url = urlparse(value)
    host = (url.hostname or "").lower()
    if url.scheme != "https":
        raise PluginError("Använd en YouTube-länk med https.")
    parts = url.path.strip("/").split("/")
    result = ""
    if host in {"youtu.be", "www.youtu.be"} and len(parts) == 1:
        result = parts[0]
    elif host in {"youtube.com", "www.youtube.com", "m.youtube.com"}:
        if url.path == "/watch":
            result = parse_qs(url.query).get("v", [""])[0]
        elif len(parts) == 2 and parts[0] in {"embed", "shorts", "live"}:
            result = parts[1]
    if not VIDEO_ID.fullmatch(result):
        raise PluginError(f"Ogiltig YouTube-länk eller video-id: {value}")
    return result


def on_pre_build(config):
    global VIDEOS
    VIDEOS = yaml.safe_load((ROOT / "data/videos.yml").read_text(encoding="utf-8"))
    if not isinstance(VIDEOS, dict) or not VIDEOS:
        raise PluginError("data/videos.yml måste innehålla minst en film.")
    for key, video in VIDEOS.items():
        if not isinstance(key, str) or not re.fullmatch(r"film-\d{2}", key):
            raise PluginError(f"Ogiltigt filmnummer: {key}")
        if not isinstance(video, dict) or not video.get("title") or not video.get("duration"):
            raise PluginError(f"Titel eller längd saknas för {key}.")
        if video.get("youtube") is not None:
            youtube_id(video["youtube"])


def on_page_markdown(markdown, page, config, files):
    if page.file.src_uri == "index.md":
        markers = MARKER.findall(markdown)
        if sorted(markers) != sorted(VIDEOS):
            raise PluginError("Varje film i data/videos.yml måste ha exakt en plats på kurssidan.")

    def render(match):
        key = match.group(1)
        if key not in VIDEOS:
            raise PluginError(f"Okänd film: {key}")
        video = VIDEOS[key]
        title = escape(str(video["title"]), quote=True)
        duration = escape(str(video["duration"]))
        number = int(key[-2:])
        caption = f"Film {number} · {duration}"
        if video.get("youtube") is None:
            return (
                f'<div class="course-video course-video--pending" role="note" '
                f'aria-label="{title}: videon kommer snart">'
                f'<p class="course-video__caption">{caption}</p>'
                '<p class="course-video__title">Videon kommer snart</p></div>'
            )
        identifier = youtube_id(video["youtube"])
        return (
            '<div class="course-video">'
            f'<button type="button" class="course-video__play" '
            f'data-youtube-id="{identifier}" data-video-title="{title}" '
            f'aria-label="Spela {title}">'
            '<span class="course-video__symbol" aria-hidden="true">▷</span>'
            f'<span class="course-video__caption">{caption}</span>'
            f'<span class="course-video__title">{title}</span>'
            '<span>Spela filmen</span></button></div>'
            f'<p class="course-video__external"><a '
            f'href="https://www.youtube.com/watch?v={identifier}" '
            'target="_blank" rel="noopener noreferrer">Öppna på YouTube</a>'
            ' · Spelaren laddas när du trycker på spela.</p>'
        )

    return MARKER.sub(render, markdown)
