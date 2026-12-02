# Dec 2 pipeline (Los Santos Moments)
discover.py: list recent Twitch clips per creator, skip indexed slugs, keep GTA VI category.
render.py: 1080x1920 layout (facecam top, gameplay, hook, credit) + word-highlight captions via captions.py (faster-whisper small, int8; `pip install faster-whisper`).
upload.py / yt_tok.py: YouTube Data API upload with dedup gate; creds from vault write-file (delete after use).
batch.py: today's items (edit per pass). Rebuild dedup index first (scripts/build_published_index.py), gate needs it <6h old.
