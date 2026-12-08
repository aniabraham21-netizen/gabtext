# gabtext — free text-to-MP3 web app

A mobile-friendly text-to-speech app using Microsoft Edge's online neural voices through the open-source `edge-tts` Python package. No paid API key is required. Internet access is required to generate audio.

## Run locally

1. Install Python 3.10 or newer.
2. Open a terminal in this project folder.
3. Run:

   ```bash
   python -m venv .venv
   # Windows:
   .venv\Scripts\activate
   # macOS/Linux:
   source .venv/bin/activate
   pip install -r requirements.txt
   python server.py
   ```

4. Open http://127.0.0.1:8000 in your browser.

## Deploy

This is a Python web service, not a static-only website. Deploy the project to a Python-compatible host that supports Flask and a start command such as `gunicorn server:app`. Set the build/install command to `pip install -r requirements.txt` and the start command to `gunicorn server:app`. Free hosting availability, sleep limits and outbound network rules vary by provider and may change.

## Included voices

- Nigerian English male: `en-NG-AbeoNeural`
- Nigerian English female: `en-NG-EzinneNeural`
- British and US English alternatives

Voice availability is controlled by Microsoft's speech service and may change. This project uses an unofficial community package to access the service; it is not affiliated with or endorsed by Microsoft or Speechify.

## Limits and privacy

- 5,000 characters per request in this starter version.
- Audio generation requires an internet connection.
- The script is sent to the voice service for synthesis. Do not submit sensitive or confidential text.
- This starter has no accounts, database, payment system or usage quota. Add rate limiting and abuse protection before opening a public deployment.
