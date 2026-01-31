import os
from groq import Groq

# Initialize Groq client
client = Groq(
    api_key=os.getenv("GROQ_API_KEY")
)

def generate_content(topic, length="brief", mode="text"):
    """
    Generates content using Groq LLM based on mode.
    mode: text | code | audio | image_prompt
    """

    if mode == "code":
        prompt = f"""
Generate ONLY valid Python code.
Do NOT include explanations.
Do NOT include markdown.
Do NOT include bullet points.
Do NOT include headings.
Only output runnable Python code.

Task:
{topic}
"""
    elif mode == "audio":
        prompt = f"""
Explain the following topic in a clear, friendly way
suitable for audio narration. Keep it concise.

Topic:
{topic}
"""
    elif mode == "image_prompt":
        prompt = f"""
Generate a short descriptive prompt suitable for
AI image generation.

Topic:
{topic}
"""
    else:
        prompt = f"""
Explain the following topic in {length} detail
using simple language.

Topic:
{topic}
"""

    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {"role": "user", "content": prompt}
        ],
        temperature=0.3,
        max_tokens=800
    )

    return response.choices[0].message.content.strip()
