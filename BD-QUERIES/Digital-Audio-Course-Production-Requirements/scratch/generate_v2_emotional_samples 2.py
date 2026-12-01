import asyncio
import os
import edge_tts

OUTPUT_DIR = "/Users/ashu/.gemini/antigravity/brain/63655506-1285-4c72-a794-4a073af4d14c/audio_samples"
os.makedirs(OUTPUT_DIR, exist_ok=True)

SSML_TEMPLATE = """<speak version="1.0" xmlns="http://www.w3.org/2001/10/synthesis" xml:lang="en-GB">
<voice name="{voice}">
<prosody rate="{rate}" pitch="{pitch}">
Welcome to The 7 D’s of Growth and Success.
<break time="1300ms"/>
I am so glad you are here.
<break time="1100ms"/>
Whatever brought you to this moment... an ambition, a setback, a desire to begin again... you belong in this learning journey.
<break time="1500ms"/>
You do not have to be perfect. You do not have to know every answer.
<break time="800ms"/>
You only need to be willing to take your next step.
<break time="1800ms"/>
My name is Valencia. I am the founder of Set For Life Coaching Ltd. I am a coach, an author, an entrepreneur, and a theology student.
<break time="1300ms"/>
I have written 7 Keys to a Successful Marriage, and developed Flawless Skin by VCY... a skincare brand inspired by my passion for helping people feel confident in their natural skin.
<break time="1500ms"/>
My journey has included challenges as well as opportunities.
<break time="900ms"/>
I am still growing, and that is exactly why I believe in this programme.
<break time="1700ms"/>
Over seven lessons, we will explore Destiny, Drive, Determination, Discipline, Dedication, Diligence, and Development.
<break time="1500ms"/>
Listen with your workbook beside you. You may pause at any time. Your answers are for you... you never have to disclose something personal.
<break time="1500ms"/>
After the seven lessons, you will also receive a small bonus teaching: Money Flows Like Water.
<break time="1800ms"/>
Take a slow breath.
<break time="2500ms"/>
Imagine yourself seven weeks from now.
<break time="1200ms"/>
What one change would make you proud?
<break time="2500ms"/>
Write it down.
<break time="4000ms"/>
Now... let us begin.
</prosody>
</voice>
</speak>"""

SAMPLES = [
    {
        "voice": "en-GB-SoniaNeural",
        "rate": "-10%",
        "pitch": "-1.5Hz",
        "filename": "SetForLife_Rec00_V2_Option1_GroundedWarmth.mp3",
        "label": "Option 1: Grounded & Nurturing Life Coach (Sonia - Warm, Deep, Reassuring)"
    },
    {
        "voice": "en-GB-LibbyNeural",
        "rate": "-6%",
        "pitch": "+0Hz",
        "filename": "SetForLife_Rec00_V2_Option2_UpliftingMentor.mp3",
        "label": "Option 2: Poised & Uplifting Motivational Mentor (Libby - Inspiring, Clear, Poised)"
    },
    {
        "voice": "en-GB-MaisieNeural",
        "rate": "-8%",
        "pitch": "-0.5Hz",
        "filename": "SetForLife_Rec00_V2_Option3_HeartfeltConnection.mp3",
        "label": "Option 3: Heartfelt & Conversational Friend (Maisie - Intimate, Personal Connection)"
    }
]

async def main():
    for item in SAMPLES:
        out_path = os.path.join(OUTPUT_DIR, item["filename"])
        print(f"Generating {item['label']}...")
        ssml = SSML_TEMPLATE.format(voice=item["voice"], rate=item["rate"], pitch=item["pitch"])
        comm = edge_tts.Communicate(text=ssml, voice=item["voice"])
        await comm.save(out_path)
        print(f"Successfully generated: {out_path} ({os.path.getsize(out_path)} bytes)")

if __name__ == "__main__":
    asyncio.run(main())
