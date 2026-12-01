import asyncio
import os
import subprocess
import tempfile
import edge_tts

OUTPUT_DIR = "/Users/ashu/.gemini/antigravity/brain/63655506-1285-4c72-a794-4a073af4d14c/audio_samples"
os.makedirs(OUTPUT_DIR, exist_ok=True)

# Clean phrases (NO XML tags!) paired with pause duration in seconds after each phrase
PHRASES = [
    ("Welcome to The 7 D’s of Growth and Success.", 1.2),
    ("I am so glad you are here.", 1.4),
    ("Whatever brought you to this moment—an ambition, a setback, a desire to begin again—you belong in this learning journey.", 1.5),
    ("You do not have to be perfect.", 1.0),
    ("You do not have to know every answer.", 1.2),
    ("You only need to be willing to take your next step.", 1.6),
    ("My name is Valencia, I am the founder of Set For Life Coaching Ltd. I am a coach, an author, an entrepreneur, and a theology student.", 1.5),
    ("I have written 7 Keys to a Successful Marriage, and developed Flawless Skin by VCY, a skincare brand inspired by my passion for helping people feel confident in their natural skin.", 1.6),
    ("My journey has included challenges, as well as opportunities. I am still growing, and that is exactly why I believe in this programme.", 1.8),
    ("Over seven lessons, we will explore Destiny, Drive, Determination, Discipline, Dedication, Diligence, and Development.", 1.5),
    ("Listen with your workbook beside you. You may pause at any time. Your answers are for you; you never have to disclose something personal.", 1.6),
    ("After the seven lessons, you will also receive a small bonus teaching: Money Flows Like Water.", 2.0),
    ("Take a slow breath.", 2.2),
    ("Imagine yourself seven weeks from now. What one change would make you proud?", 2.8),
    ("Write it down.", 4.0),
    ("Now, let us begin.", 0.5),
]


def make_silence_mp3(duration_sec: float, out_path: str) -> None:
    """Create a silent MP3-compatible chunk? Actually we stitch raw PCM via afconvert -> AIFF -> AAC/MP3 or concat."""
    pass


async def synthesize_clean_profile(voice_id: str, rate: str, pitch: str, out_filename: str):
    out_path = os.path.join(OUTPUT_DIR, out_filename)
    with tempfile.TemporaryDirectory() as tmpdir:
        pcm_chunks = []
        sample_rate = 24000
        for idx, (text, pause_sec) in enumerate(PHRASES):
            mp3_part = os.path.join(tmpdir, f"part_{idx}.mp3")
            wav_part = os.path.join(tmpdir, f"part_{idx}.wav")
            comm = edge_tts.Communicate(text=text, voice=voice_id, rate=rate, pitch=pitch)
            await comm.save(mp3_part)
            # Convert mp3 chunk to raw 16-bit PCM 24kHz mono using macOS afconvert
            subprocess.run(
                ["afconvert", "-f", "WAVE", "-d", f"LEI16@{sample_rate}", "-c", "1", mp3_part, wav_part],
                check=True,
                stdout=subprocess.DEVNULL,
                stderr=subprocess.DEVNULL,
            )
            import wave
            with wave.open(wav_part, "rb") as w:
                pcm_chunks.append(w.readframes(w.getnframes()))
            # Append exact silence frames
            silence_frames = int(sample_rate * pause_sec)
            pcm_chunks.append(b"\x00\x00" * silence_frames)

        stitched_wav = os.path.join(tmpdir, "stitched.wav")
        import wave
        with wave.open(stitched_wav, "wb") as w_out:
            w_out.setnchannels(1)
            w_out.setsampwidth(2)
            w_out.setframerate(sample_rate)
            w_out.writeframes(b"".join(pcm_chunks))

        # Export clean M4A (AAC) which plays natively on WhatsApp, iPhone, Mac, Windows, Android
        # Wait: keep .m4a or check if we can also keep clean single-shot mp3
        m4a_out = out_path.replace(".mp3", ".m4a")
        subprocess.run(
            ["afconvert", "-f", "m4af", "-d", "aac", stitched_wav, m4a_out],
            check=True,
        )
        print(f"Generated clean stitched audio: {m4a_out} ({os.path.getsize(m4a_out)} bytes)")


async def main():
    profiles = [
        ("en-GB-SoniaNeural", "-5%", "-2Hz", "SetForLife_Rec00_Clean_Option1_WarmCoach_Sonia.mp3"),
        ("en-GB-LibbyNeural", "-4%", "-1Hz", "SetForLife_Rec00_Clean_Option2_Inspiring_Libby.mp3"),
        ("en-GB-SoniaNeural", "-8%", "-1Hz", "SetForLife_Rec00_Clean_Option3_Reflective_Sonia.mp3"),
    ]
    for v_id, rate, pitch, fname in profiles:
        await synthesize_clean_profile(v_id, rate, pitch, fname)


if __name__ == "__main__":
    asyncio.run(main())
