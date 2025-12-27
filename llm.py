import os
from transformers import pipeline

summarizer = None
AI_OFF = os.environ.get('AI_OFF', 'False').lower() in ('true', '1', 't')

def summarize_text(text: str) -> str:
    global summarizer
    if AI_OFF:
        return "AI functionality is disabled."

    if summarizer is None:
        summarizer = pipeline("summarization", model="sshleifer/distilbart-cnn-12-6")

    summary = summarizer(text, max_length=150, min_length=30, do_sample=False)
    return summary[0]["summary_text"]
