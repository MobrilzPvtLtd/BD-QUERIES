import asyncio
import os
import edge_tts

OUTPUT_DIR = "/Users/ashu/.gemini/antigravity/brain/63655506-1285-4c72-a794-4a073af4d14c/audio_samples"
os.makedirs(OUTPUT_DIR, exist_ok=True)

SSML_TEMPLATE = """<speak version="1.0" xmlns="http://www.w3.org/2001/10/synthesis" xml:lang="en-GB">
<voice name="{voice}">
<prosody rate="{rate}" pitch="{pitch}">
Welcome to The 7 D’s of Growth and Success.
<break time="1200ms"/>
I am so glad you are here.
<break time="1400ms"/>
Whatever brought you to this moment—an ambition, a setback, a desire to begin again—you belong in this learning journey.
<break time="1500ms"/>
You do not have to be perfect.
<break time="1000ms"/>
You do not have to know every answer.
<break time="1200ms"/>
You only need to be willing to take your next step.
<break time="1600ms"/>
My name is Valencia. I am the founder of Set For Life Coaching Ltd. I am a coach, an author, an entrepreneur, and a theology student.
<break time="1500ms"/>
I have written 7 Keys to a Successful Marriage, and developed Flawless Skin by VCY, a skincare brand inspired by my passion for helping people feel confident in their natural skin.
<break time="1600ms"/>
My journey has included challenges, as well as opportunities. I am still growing... and that is exactly why I believe in this programme.
<break time="1800ms"/>
Over seven lessons, we will explore Destiny, Drive, Determination, Discipline, Dedication, Diligence, and Development.
<break time="1500ms"/>
Listen with your workbook beside you. You may pause at any time. Your answers are for you; you never have to disclose something personal.
<break time="1600ms"/>
After the seven lessons, you will also receive a small bonus teaching: Money Flows Like Water.
<break time="2000ms"/>
Take a slow breath.
<break time="2200ms"/>
Imagine yourself seven weeks from now. What one change would make you proud?
<break time="2800ms"/>
Write it down.
<break time="4000ms"/>
Now... let us begin.
</prosody>
</voice>
</speak>"""

async def generate():
    profiles = [
        {
            "id": "en-GB-SoniaNeural",
            "rate": "-9%",
            "pitch": "-2Hz",
            "filename": "SetForLife_Rec00_Sample1_GroundedCoach_Sonia.mp3",
            "label": "Sample 1: The Grounded Transformational Coach (Warm, Deep, Reassuring)"
        },
        {
            "id": "en-GB-LibbyNeural",
            "rate": "-7%",
            "pitch": "-1Hz",
            "filename": "SetForLife_Rec00_Sample2_InspiringMentor_Libby.mp3",
            "label": "Sample 2: The Poised & Inspiring Leader (Clear, Uplifting, Engaging)"
        },
        {
            "id": "en-GB-SoniaNeural",
            "rate": "-12%",
            "pitch": "-1Hz",
            "filename": "SetForLife_Rec00_Sample3_IntimateConnection_Sonia.mp3",
            "label": "Sample 3: The Intimate Personal Confidante (Conversational, Slow, Reflective)"
        }
    ]

    for p in profiles:
        out_path = os.path.join(OUTPUT_DIR, p["filename"])
        print(f"Generating {p['label']}...")
        ssml = SSML_TEMPLATE.format(voice=p["id"], rate=p["rate"], pitch=p["pitch"])
        comm = edge_tts.Communicate(text=ssml, voice=p["id"])
        await comm.save(out_path)
        print(f"Saved: {out_path} ({os.path.getsize(out_path)} bytes)")

if __name__ == "__main__":
    asyncio.run(generate())
