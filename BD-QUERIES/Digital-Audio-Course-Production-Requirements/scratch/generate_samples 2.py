import asyncio
import os
import edge_tts

# Audio Output Directory
OUTPUT_DIR = "/Users/ashu/.gemini/antigravity/brain/63655506-1285-4c72-a794-4a073af4d14c/audio_samples"
os.makedirs(OUTPUT_DIR, exist_ok=True)

# Module 1: Destiny Script with calibrated SSML reflection breaks
SCRIPT_SSML = """
<speak version="1.0" xmlns="http://www.w3.org/2001/10/synthesis" xml:lang="en-GB">
    <voice name="{voice}">
        <prosody rate="-6%" pitch="+0Hz">
            Welcome to The 7 D’s of Growth &amp; Success, brought to you by Set For Life Coaching Ltd.
            <break time="1200ms" />
            Today, we begin with our first powerful principle: Destiny.
            <break time="1000ms" />
            Have you ever felt that you were working hard, doing everything you could, yet still unsure where your life was heading?
            <break time="1500ms" />
            You are not alone.
            <break time="1200ms" />
            Destiny is about discovering your purpose, recognising your gifts, and choosing a meaningful direction for your future.
            <break time="1000ms" />
            Your circumstances today do not have to determine where you finish tomorrow.
            <break time="1400ms" />
            Imagine Amina, a woman who feels uncertain about her career. She begins volunteering with young people and discovers that she has a natural ability to encourage and mentor others. Through that experience, she starts to recognise a direction she had never previously considered.
            <break time="1400ms" />
            Amina did not discover every answer overnight. She discovered her next step.
            <break time="1400ms" />
            And that is where meaningful growth begins.
            <break time="1500ms" />
            You do not need to have your entire future figured out. You need a direction, a willingness to learn, and the courage to begin.
            <break time="1800ms" />
            Now, take a moment and ask yourself:
            <break time="1500ms" />
            What truly matters to me?
            <break time="2500ms" />
            What gifts and abilities do I already possess?
            <break time="2500ms" />
            And if fear were no longer holding me back, what meaningful goal would I pursue?
            <break time="3000ms" />
            Remember, your journey is unique. Do not compare your beginning with somebody else’s progress.
            <break time="1400ms" />
            Your challenge today is to write one sentence describing your purpose and identify one small action you can take this week.
            <break time="1500ms" />
            Your destiny begins to take shape when you give your purpose direction.
            <break time="1500ms" />
            This is Set For Life Coaching, where we believe in discovering your potential, taking action, and growing towards meaningful success.
        </prosody>
    </voice>
</speak>
"""

async def generate_audio():
    voices = [
        {
            "id": "en-GB-SoniaNeural",
            "filename": "SetForLife_Module1_Sample_OptionA_WarmCoach.mp3",
            "title": "Option A - Warm & Confident Coach (Sonia)"
        },
        {
            "id": "en-GB-LibbyNeural",
            "filename": "SetForLife_Module1_Sample_OptionB_InspiringMentor.mp3",
            "title": "Option B - Clear & Inspiring Mentor (Libby)"
        }
    ]

    for v in voices:
        output_path = os.path.join(OUTPUT_DIR, v["filename"])
        print(f"Generating {v['title']}...")
        ssml_content = SCRIPT_SSML.format(voice=v["id"]).strip()
        
        # Edge TTS Communicate with SSML
        communicate = edge_tts.Communicate(text=ssml_content, voice=v["id"])
        # Wait, edge-tts Communicate supports raw text with rate/pitch, or SSML directly if passed properly
        # In edge-tts, if passing text, rate and pitch can be passed directly as args:
        communicate = edge_tts.Communicate(
            text="""Welcome to The 7 D’s of Growth & Success, brought to you by Set For Life Coaching Ltd.

Today, we begin with our first powerful principle: Destiny.

Have you ever felt that you were working hard, doing everything you could, yet still unsure where your life was heading?

You are not alone.

Destiny is about discovering your purpose, recognising your gifts and choosing a meaningful direction for your future.

Your circumstances today do not have to determine where you finish tomorrow.

Imagine Amina, a woman who feels uncertain about her career. She begins volunteering with young people and discovers that she has a natural ability to encourage and mentor others. Through that experience, she starts to recognise a direction she had never previously considered.

Amina did not discover every answer overnight. She discovered her next step.

And that is where meaningful growth begins.

You do not need to have your entire future figured out. You need a direction, a willingness to learn and the courage to begin.

Now, take a moment and ask yourself:

What truly matters to me?

What gifts and abilities do I already possess?

And if fear were no longer holding me back, what meaningful goal would I pursue?

Remember, your journey is unique. Do not compare your beginning with somebody else’s progress.

Your challenge today is to write one sentence describing your purpose and identify one small action you can take this week.

Your destiny begins to take shape when you give your purpose direction.

This is Set For Life Coaching, where we believe in discovering your potential, taking action and growing towards meaningful success.""",
            voice=v["id"],
            rate="-6%",
            pitch="+0Hz"
        )
        await communicate.save(output_path)
        print(f"Saved: {output_path} (Size: {os.path.getsize(output_path)} bytes)")

if __name__ == "__main__":
    asyncio.run(generate_audio())
