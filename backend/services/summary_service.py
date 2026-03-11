from azure.ai.inference import ChatCompletionsClient
from azure.ai.inference.models import SystemMessage, UserMessage
from azure.core.credentials import AzureKeyCredential
from config import settings
import json

def generate_summary(transcript_text: str) -> dict:
    client = ChatCompletionsClient(
        endpoint=settings.GITHUB_ENDPOINT,
        credential=AzureKeyCredential(settings.GITHUB_TOKEN),
    )
    
    response = client.complete(
        messages=[
            SystemMessage("Analyze the meeting transcript and provide a JSON response with 'topic' and 'key_points'."),
            UserMessage(f"Analyze the following meeting transcript:\n{transcript_text}"),
        ],
        model=settings.GITHUB_MODEL,
        temperature=0.3
    )
    
    content = response.choices[0].message.content
    
    # Handle potential markdown code blocks in the response
    if "```json" in content:
        content = content.split("```json")[1].split("```")[0].strip()
    elif "```" in content:
        content = content.split("```")[1].split("```")[0].strip()

    try:
        return json.loads(content)
    except json.JSONDecodeError:
        return {"topic": "Unknown", "key_points": []}