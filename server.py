import asyncio
import os
from flask import Flask, request, jsonify, send_file
from io import BytesIO
import edge_tts

app = Flask(__name__, static_folder="static")
MAX_CHARS = 5000
ALLOWED_VOICES = {
    "en-NG-AbeoNeural", "en-NG-EzinneNeural",
    "en-GB-RyanNeural", "en-US-GuyNeural", "en-US-JennyNeural"
}

@app.get("/")
def home():
    return send_file(os.path.join(app.static_folder, "index.html"))

@app.post("/api/tts")
def make_audio():
    data = request.get_json(silent=True) or {}
    text = str(data.get("text", "")).strip()
    voice = data.get("voice", "en-NG-AbeoNeural")
    try:
        rate = max(-30, min(30, int(data.get("rate", 0))))
        pitch = max(-10, min(10, int(data.get("pitch", 0))))
    except (TypeError, ValueError):
        return jsonify(error="Invalid voice settings."), 400
    if not text:
        return jsonify(error="Please enter some text."), 400
    if len(text) > MAX_CHARS:
        return jsonify(error=f"Please keep your script under {MAX_CHARS} characters."), 400
    if voice not in ALLOWED_VOICES:
        return jsonify(error="That voice is not available."), 400

    async def render():
        audio = BytesIO()
        communicate = edge_tts.Communicate(
            text, voice, rate=f"{rate:+d}%", pitch=f"{pitch:+d}Hz"
        )
        async for chunk in communicate.stream():
            if chunk["type"] == "audio":
                audio.write(chunk["data"])
        audio.seek(0)
        return audio

    try:
        audio = asyncio.run(render())
        if audio.getbuffer().nbytes == 0:
            return jsonify(error="The voice service returned no audio. Try again."), 502
        return send_file(audio, mimetype="audio/mpeg", as_attachment=False,
                         download_name="gabtext-narration.mp3")
    except Exception:
        app.logger.exception("TTS generation failed")
        return jsonify(error="Voice generation failed. Please try again later."), 502

if __name__ == "__main__":
    port = int(os.environ.get("PORT", "8000"))
    app.run(host="0.0.0.0", port=port)
