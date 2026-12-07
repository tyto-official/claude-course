# Claude App Fundamentals

Course site built with MkDocs Material. The videos are hosted on YouTube; the text and practice files are published on GitHub Pages.

- Site: <https://tyto-official.github.io/claude-course/>
- Content: `docs/index.md`
- Episodes and video links: `data/videos.yml`
- Look and feel: `docs/stylesheets/course.css`
- Publishing: `.github/workflows/publish.yml`

## Work locally

Use Python 3.12 and a virtual environment. On Windows:

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m mkdocs serve
```

On macOS and Linux, the Python path in the environment is `.venv/bin/python`.

## Add a video

Upload the video to YouTube and allow embedding. Then change `youtube: null` for that episode in `data/videos.yml` to the video's full https link or its 11-character id. Keep the title, summary, anchor and duration in the same entry.

While the value is `null`, the page shows the episode's poster with "Video coming soon". With a valid link, the poster becomes a play button with a link to YouTube below it. The player uses `youtube-nocookie.com` and loads only when the learner presses play, so no YouTube code or thumbnail is loaded before that. The video plays in English; viewers choose English or Swedish subtitles in the player.

Each episode needs a poster at `docs/assets/posters/film-NN.webp` (960 × 540), a heading with the episode's anchor and one `<!-- video:film-NN -->` marker in `docs/index.md`. The build stops if any of these is missing.

## Check a change

```powershell
.\.venv\Scripts\python.exe -m mkdocs build --strict
.\.venv\Scripts\python.exe scripts/check_site.py
```

The build also checks the video links and the episode data. The link check goes through internal links, anchors and downloads in the built site. It doesn't check external sites or whether a YouTube video allows embedding.

## CI/CD

Pull requests build the site and check the links. Changes to `main`, and manual runs on `main`, run the same checks and then publish the build with GitHub's Pages actions. A failed build is not published. The workflow uses GitHub's built-in token, so no separate publishing key is needed.

In the repository settings, GitHub Pages must use **GitHub Actions** as its source. The publishing job uses the `github-pages` environment and only runs from `main`.

## Practice files

The reports and meeting notes are about Lyserno, a fictional company, and are in Swedish, as in the videos. The starter folder for episode 4 contains Q2 2025, Q2 2026 and Q3 2025. The Q3 2026 report is downloaded separately and added during the exercise.

## Fonts and images

Headings use Caveat, licensed under the SIL Open Font License (`docs/assets/fonts/OFL.txt`). The posters and the hero image are the episode thumbnails: the Claude app's home screen with the episode title in the message box and drawings from the videos.

The repository holds only the course site and its practice files. Videos, raw recordings and local settings belong to the production and are ignored by Git.
