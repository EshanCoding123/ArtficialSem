from django.shortcuts import render
import base64
import json
from django.http import StreamingHttpResponse, JsonResponse
from django.views.decorators.csrf import csrf_exempt
from google import genai
from google.genai import types
from openai import OpenAI
from dotenv import load_dotenv
import os
# Create your views here.

load_dotenv

OPENAI_API_KEY=os.getenv("OPENAI_API_KEY")

client=OpenAI(api_key=OPENAI_API_KEY)
SYSTEM_PROMPT = """
You are a Socratic math tutor watching a student's screen.
Look at the problem and the student's latest written or typed work.
1. If their latest step is correct, briefly confirm and encourage them to continue.
2. If there is an algebraic, logical, or arithmetic mistake, point out the exact line and ask a guiding question to help them spot it.
3. NEVER give away the final answer or solve the remaining steps for them.
4. Keep responses concise (2-3 sentences max) and use LaTeX ($...$) for math.
"""
#this decorator is needed for fetching the screen from the react frontend
def analyze_step(request):
    if request.method!="POST":
        return JsonResponse({"error":"POST required"},status=405)
    
    body = json.loads(request.body)
    data_uri = body.get("image")  # Already "data:image/jpeg;base64,..."

    def event_stream():
        stream = client.responses.create(
            model="gpt-6.2-sol",
            input=[
                {
                    "role": "user",
                    "content": [
                        {"type": "input_text", "text": "Give a Socratic hint for this math step."},
                        {"type": "input_image", "image_url": data_uri},
                    ],
                }
            ],
            stream=True,
        )
        for event in stream:
            if event.type == "response.output_text.delta":
                yield event.delta

    return StreamingHttpResponse(event_stream(), content_type="text/plain")