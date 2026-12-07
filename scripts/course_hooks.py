"""Version the course stylesheet, offer Markdown practice files as downloads, and build the
episode list, the course facts and the video players from data/videos.yml."""

from hashlib import sha256
from html import escape
from pathlib import Path
import re
from urllib.parse import parse_qs, urlparse

import yaml
from mkdocs.exceptions import PluginError
from mkdocs.structure.files import File


ROOT = Path(__file__).resolve().parents[1]
DOCS = ROOT / "docs"
VIDEO_ID = re.compile(r"[A-Za-z0-9_-]{11}\Z")
DURATION = re.compile(r"(\d{1,2}):([0-5]\d)\Z")
VIDEO_MARKER = re.compile(r"<!-- video:(film-\d{2}) -->")
EPISODES_MARKER = "<!-- course:episodes -->"
FACTS_MARKER = "<!-- course:facts -->"
VIDEOS = {}


def on_config(config):
    stylesheet = "stylesheets/course.css"
    if stylesheet in config.extra_css:
        version = sha256((Path(config.docs_dir) / stylesheet).read_bytes()).hexdigest()[:12]
        config.extra_css = [
            f"{path}?v={version}" if path == stylesheet else path for path in config.extra_css
        ]
    return config


class DownloadFile(File):
    """A Markdown file that learners download as it is, such as a SKILL.md, not a page."""

    def is_documentation_page(self):
        return False


def on_files(files, config):
    for file in list(files):
        if file.src_uri.startswith("downloads/") and file.is_documentation_page():
            files.remove(file)
            files.append(DownloadFile(file.src_uri, file.src_dir, file.dest_dir, file.use_directory_urls))
    return files


def youtube_id(value):
    if not isinstance(value, str):
        raise PluginError("The YouTube value must be a link, a video id or null.")
    value = value.strip()
    if VIDEO_ID.fullmatch(value):
        return value
    url = urlparse(value)
    host = (url.hostname or "").lower()
    if url.scheme != "https":
        raise PluginError("Use a YouTube link that starts with https.")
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
        raise PluginError(f"Not a valid YouTube link or video id: {value}")
    return result


def seconds(duration):
    minutes, secs = DURATION.fullmatch(duration).groups()
    return int(minutes) * 60 + int(secs)


def poster(key):
    return f"assets/posters/{key}.webp"


def on_pre_build(config):
    global VIDEOS
    VIDEOS = yaml.safe_load((ROOT / "data/videos.yml").read_text(encoding="utf-8"))
    if not isinstance(VIDEOS, dict) or not VIDEOS:
        raise PluginError("data/videos.yml must list at least one episode.")
    for key, video in VIDEOS.items():
        if not isinstance(key, str) or not re.fullmatch(r"film-\d{2}", key):
            raise PluginError(f"Not a valid episode key: {key}")
        if not isinstance(video, dict):
            raise PluginError(f"{key} must be a mapping.")
        for field in ("title", "summary", "anchor", "duration"):
            if not isinstance(video.get(field), str) or not video[field].strip():
                raise PluginError(f"{key} is missing {field}.")
        if not DURATION.fullmatch(video["duration"]):
            raise PluginError(f"{key}: write the duration as minutes:seconds, for example 9:55.")
        if not re.fullmatch(r"[a-z0-9-]+", video["anchor"]):
            raise PluginError(f"{key}: the anchor may only contain a-z, 0-9 and hyphens.")
        if not (DOCS / poster(key)).is_file():
            raise PluginError(f"{key}: the poster {poster(key)} is missing.")
        if video.get("youtube") is not None:
            youtube_id(video["youtube"])


def image(key):
    return (
        f'<img src="{poster(key)}" alt="" width="960" height="540" '
        'loading="lazy" decoding="async">'
    )


def episodes():
    items = []
    for key, video in VIDEOS.items():
        duration = escape(video["duration"])
        items.append(
            f'<li><a class="course-episode" href="#{escape(video["anchor"])}">'
            f'<span class="course-episode__thumb">{image(key)}'
            f'<span class="course-episode__duration">{duration}</span></span>'
            '<span class="course-episode__text">'
            f'<span class="course-episode__number">Episode {key[-2:]}</span>'
            f'<span class="course-episode__title">{escape(video["title"])}</span>'
            f'<span class="course-episode__summary">{escape(video["summary"])}</span>'
            "</span></a></li>"
        )
    return (
        '<nav class="course-episodes" aria-label="Episodes">'
        f'<ol>{"".join(items)}</ol></nav>'
    )


def facts():
    total = round(sum(seconds(v["duration"]) for v in VIDEOS.values()) / 60)
    count = len(VIDEOS)
    return (
        f'<p class="course-facts">{count} episodes · {total} minutes · '
        "English, with English and Swedish subtitles</p>"
    )


def player(key):
    if key not in VIDEOS:
        raise PluginError(f"Unknown episode: {key}")
    video = VIDEOS[key]
    title = escape(video["title"], quote=True)
    number = int(key[-2:])
    duration = escape(video["duration"])
    if video.get("youtube") is None:
        return (
            f'<div class="course-video course-video--pending" role="img" '
            f'aria-label="Episode {number}, {title}: video coming soon">'
            f"{image(key)}"
            f'<span class="course-video__badge">Video coming soon · {duration}</span></div>'
        )
    identifier = youtube_id(video["youtube"])
    return (
        '<div class="course-video">'
        f'<button type="button" class="course-video__play" '
        f'data-youtube-id="{identifier}" data-video-title="{title}" '
        f'aria-label="Play episode {number}, {title}">'
        f"{image(key)}"
        '<span class="course-video__badge"><span class="course-video__symbol" '
        f'aria-hidden="true"></span>Play · {duration}</span></button></div>'
        '<p class="course-video__external"><a '
        f'href="https://www.youtube.com/watch?v={identifier}" '
        'target="_blank" rel="noopener noreferrer">Watch on YouTube</a>'
        " · The player loads when you press play.</p>"
    )


def on_page_markdown(markdown, page, config, files):
    if page.file.src_uri == "index.md":
        markers = VIDEO_MARKER.findall(markdown)
        if sorted(markers) != sorted(VIDEOS):
            raise PluginError("Each episode in data/videos.yml needs exactly one player on the course page.")
        for key, video in VIDEOS.items():
            if f"{{ #{video['anchor']} }}" not in markdown:
                raise PluginError(f"{key}: no heading on the course page has the anchor #{video['anchor']}.")
        markdown = markdown.replace(EPISODES_MARKER, episodes()).replace(FACTS_MARKER, facts())
    return VIDEO_MARKER.sub(lambda match: player(match.group(1)), markdown)
