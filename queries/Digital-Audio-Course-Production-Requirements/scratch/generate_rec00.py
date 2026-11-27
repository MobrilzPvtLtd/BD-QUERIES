import asyncio
import os
import edge_tts

OUTPUT_DIR = "/Users/ashu/.gemini/antigravity/brain/63655506-1285-4c72-a794-4a073af4d14c/audio_samples"
os.makedirs(OUTPUT_DIR, exist_ok=True)

SCRIPT_TEXT = """Welcome to The 7 D’s of Growth & Success.

I am so glad you are here. Whatever brought you to this moment—an ambition, a setback, a desire to begin again—you belong in this learning journey.

You do not have to be perfect. You do not have to know every answer. You only need to be willing to take your next step.

My name is Valencia, I am the founder of Set For Life Coaching Ltd. I am a coach, an author, an entrepreneur and a theology student.

I have written 7 Keys to a Successful Marriage, and developed Flawless Skin by VCY, a skincare brand inspired by my passion for helping people feel confident in their natural skin.

My journey has included challenges as well as opportunities. I am still growing, and that is exactly why I believe in this programme.

Over seven lessons, we will explore Destiny, Drive, Determination, Discipline, Dedication, Diligence, and Development.

Listen with your workbook beside you. You may pause at any time. Your answers are for you; you never have to disclose something personal.

After the seven lessons, you will also receive a small bonus teaching: Money Flows Like Water.

Take a slow breath. Imagine yourself seven weeks from now. What one change would make you proud?

Write it down.

Now, let us begin."""

async def generate_rec00():
    samples = [
        {
            "id": "en-GB-SoniaNeural",
            "filename": "SetForLife_Rec00_Option1_WarmReassuring.mp3",
            "rate": "-7%",
            "pitch": "-1Hz",
            "label": "Option 1: Deeply Warm & Reassuring (Sonia)"
        },
        {
            "id": "en-GB-LibbyNeural",
            "filename": "SetForLife_Rec00_Option2_InspiringMentor.mp3",
            "rate": "-5%",
            "pitch": "+0Hz",
            "label": "Option 2: Poised & Inspiring Mentor (Libby)"
        },
        {
            "id": "en-GB-MaisieNeural",
            "filename": "SetForLife_Rec00_Option3_PersonalConnection.mp3",
            "rate": "-6%",
            "pitch": "+0Hz",
            "label": "Option 3: Warm & Intimate Connection (Maisie)"
        }
    ]

    for s in samples:
        path = os.path.join(OUTPUT_DIR, s["filename"])
        print(f"Generating {s['label']}...")
        comm = edge_tts.Communicate(text=SCRIPT_TEXT, voice=s["id"], rate=s["rate"], pitch=s["pitch"])
        await comm.save(path)
        print(f"Generated: {path} ({os.path.getsize(path)} bytes)")

if __name__ == "__main__":
    asyncio.run(generate_rec00())
