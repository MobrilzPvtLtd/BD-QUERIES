"""
ElevenLabs Production & Voice Cloning Script for Set For Life Coaching Ltd
Generates:
1-3: Three expressive British female coaching voice samples for Recording 00.
4:   Cloned voice sample using Mariam's actual WhatsApp voice note.

Usage:
  export ELEVENLABS_API_KEY="your_api_key_here"
  python3 generate_elevenlabs_samples.py
"""
import os
import sys
import json
import urllib.request
import urllib.error

API_KEY = os.environ.get("ELEVENLABS_API_KEY", "").strip()
OUTPUT_DIR = "/Users/ashu/.gemini/antigravity/brain/63655506-1285-4c72-a794-4a073af4d14c/audio_samples"
CLIENT_VOICE_NOTE = "/Users/ashu/Downloads/WhatsApp Ptt 2026-11-24 at 4.37.48 PM.ogg"

SCRIPT_TEXT = """Welcome to The 7 D’s of Growth & Success.
...
I am so glad you are here. Whatever brought you to this moment — an ambition, a setback, a desire to begin again — you belong in this learning journey.
...
You do not have to be perfect. You do not have to know every answer. You only need to be willing to take your next step.
...
My name is Valencia. I am the founder of Set For Life Coaching Ltd. I am a coach, an author, an entrepreneur, and a theology student.
...
I have written 7 Keys to a Successful Marriage, and developed Flawless Skin by VCY, a skincare brand inspired by my passion for helping people feel confident in their natural skin.
...
My journey has included challenges, as well as opportunities. I am still growing... and that is exactly why I believe in this programme.
...
Over seven lessons, we will explore Destiny, Drive, Determination, Discipline, Dedication, Diligence, and Development.
...
Listen with your workbook beside you. You may pause at any time. Your answers are for you; you never have to disclose something personal.
...
After the seven lessons, you will also receive a small bonus teaching: Money Flows Like Water.
...
Take a slow breath... Imagine yourself seven weeks from now. What one change would make you proud?
...
Write it down.
...
Now, let us begin."""


def elevenlabs_tts(voice_id: str, out_file: str, stability: float, similarity: float, style: float):
    url = f"https://api.elevenlabs.io/v1/text-to-speech/{voice_id}"
    payload = {
        "text": SCRIPT_TEXT,
        "model_id": "eleven_multilingual_v2",
        "voice_settings": {
            "stability": stability,
            "similarity_boost": similarity,
            "style": style,
            "use_speaker_boost": True,
        },
    }
    req = urllib.request.Request(
        url,
        data=json.dumps(payload).encode("utf-8"),
        headers={
            "xi-api-key": API_KEY,
            "Content-Type": "application/json",
            "Accept": "audio/mpeg",
        },
        method="POST",
    )
    with urllib.request.urlopen(req, timeout=120) as resp:
        data = resp.read()
    out_path = os.path.join(OUTPUT_DIR, out_file)
    with open(out_path, "wb") as f:
        f.write(data)
    print(f"Saved ElevenLabs sample: {out_path} ({len(data)} bytes)")


def clone_client_voice(name: str, audio_path: str) -> str:
    """Upload client voice note to ElevenLabs Instant Voice Cloning and return new voice_id."""
    import mimetypes
    boundary = "----ElevenLabsVoiceCloneBoundary"
    with open(audio_path, "rb") as f:
        audio_bytes = f.read()

    body = (
        f"--{boundary}\r\n"
        f'Content-Disposition: form-data; name="name"\r\n\r\n{name}\r\n'
        f"--{boundary}\r\n"
        f'Content-Disposition: form-data; name="description"\r\n\r\nWarm mature British female life coach voice cloned from client reference\r\n'
        f"--{boundary}\r\n"
        f'Content-Disposition: form-data; name="files"; filename="{os.path.basename(audio_path)}"\r\n'
        f"Content-Type: audio/ogg\r\n\r\n"
    ).encode("utf-8") + audio_bytes + f"\r\n--{boundary}--\r\n".encode("utf-8")

    req = urllib.request.Request(
        "https://api.elevenlabs.io/v1/voices/add",
        data=body,
        headers={
            "xi-api-key": API_KEY,
            "Content-Type": f"multipart/form-data; boundary={boundary}",
        },
        method="POST",
    )
    with urllib.request.urlopen(req, timeout=120) as resp:
        res = json.loads(resp.read().decode("utf-8"))
    return res["voice_id"]


def main():
    if not API_KEY:
        print("ERROR: ELEVENLABS_API_KEY environment variable is not set.")
        sys.exit(1)

    os.makedirs(OUTPUT_DIR, exist_ok=True)

    # 3 Expressive British Female Voices in ElevenLabs
    presets = [
        # (voice_id, filename, stability, similarity, style)
        ("XB0fDUnXU5powFXDhCwa", "SetForLife_Rec00_ElevenLabs_1_Charlotte_WarmCoach.mp3", 0.40, 0.80, 0.35),
        ("pFZP5JQG7iQjIQuC4Bku", "SetForLife_Rec00_ElevenLabs_2_Lily_VelvetMentor.mp3", 0.42, 0.82, 0.30),
        ("Xb7hH8MSUJpSbSDYk0k2", "SetForLife_Rec00_ElevenLabs_3_Alice_InspiringLeader.mp3", 0.45, 0.80, 0.25),
    ]

    for vid, fname, stab, sim, sty in presets:
        print(f"Generating {fname}...")
        elevenlabs_tts(vid, fname, stab, sim, sty)

    # 4th Sample: Clone Client's Own Voice
    if os.path.exists(CLIENT_VOICE_NOTE):
        print("Cloning client voice from WhatsApp audio note...")
        cloned_id = clone_client_voice("Mariam_SetForLife_Clone", CLIENT_VOICE_NOTE)
        print(f"Cloned voice_id: {cloned_id}")
        elevenlabs_tts(
            cloned_id,
            "SetForLife_Rec00_ElevenLabs_4_ClientVoiceClone.mp3",
            stability=0.38,
            similarity=0.88,
            style=0.30,
        )


if __name__ == "__main__":
    main()
