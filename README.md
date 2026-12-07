# Claude – grundkurs

Kurssida med MkDocs Material. Filmerna lagras på YouTube; text och övningsfiler publiceras på GitHub Pages.

- Webbplats: <https://tyto-official.github.io/claude-course/>
- Innehåll: `docs/index.md`
- Filmlänkar: `data/videos.yml`
- Utseende: `docs/stylesheets/course.css`
- Publicering: `.github/workflows/publish.yml`

## Arbeta lokalt

Använd Python 3.12 och en virtuell miljö. På Windows:

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m mkdocs serve
```

På macOS och Linux är sökvägen till Python i miljön `.venv/bin/python`.

## Lägg till en film

Ladda upp filmen på YouTube och tillåt inbäddning. Ändra sedan `youtube: null` för rätt film i `data/videos.yml` till filmens fullständiga https-länk eller dess video-id. Behåll titel och längd i samma post.

Om värdet är `null` visar sidan att filmen kommer senare. Med en giltig länk får sidan en spelknapp och en länk till YouTube. Inbäddningen använder `youtube-nocookie.com` och laddas först när deltagaren trycker på spela. Ingen YouTube-kod eller miniatyrbild laddas innan dess.

## Kontrollera ändringen

```powershell
.\.venv\Scripts\python.exe -m mkdocs build --strict
.\.venv\Scripts\python.exe scripts/check_site.py
```

Bygget kontrollerar även filmlänkarnas format. Länkkontrollen går igenom den byggda sidans interna länkar, ankare och nedladdningar. Den kontrollerar inte externa webbplatser eller om en YouTube-film tillåter inbäddning.

## CI/CD

Pull requests bygger sidan och kontrollerar länkarna. Ändringar i `main` och manuell körning på `main` kör samma kontroller och publicerar därefter byggresultatet med GitHubs Pages-actions. Ett misslyckat bygge publiceras inte. Flödet använder GitHubs inbyggda token; ingen egen publiceringsnyckel behövs.

GitHub Pages ska ha **GitHub Actions** som publiceringskälla i repots inställningar. Publiceringsjobbet använder miljön `github-pages` och körs bara från `main`.

## Övningsmaterial

Rapporterna handlar om det påhittade företaget Lyserno och kommer från kursens befintliga övningsmaterial. Startpaketet för avsnitt 4 innehåller Q2 2025, Q2 2026 och Q3 2025. Rapporten för Q3 2026 hämtas separat och läggs till under övningen.

Publiceringsrepot innehåller bara kurssidan och avsedda övningsfiler. Videor, råinspelningar och lokala inställningar hör till produktionen och ignoreras av Git.
