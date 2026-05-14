import json
import os
from groq import Groq
from dotenv import load_dotenv

load_dotenv()

client = Groq(api_key=os.getenv("GROQ_API_KEY"))

def get_ai_insights(summary: dict, user_question: str = None, chat_history: list = None) -> str:

    system_prompt = """You are a senior data analyst.
You have been given a dataset profile and are answering questions about it.
Be specific, use numbers from the data, and write clearly for a business audience."""

    base_context = f"""
Dataset Profile:
- Shape: {summary['shape'][0]} rows x {summary['shape'][1]} columns
- Columns: {summary['columns']}
- Null counts: {summary['null_counts']}
- Numeric statistics: {json.dumps(summary.get('numeric_stats', {}), indent=2)}
- Top correlations: {json.dumps(summary.get('top_correlations', {}), indent=2)}
"""

    messages = [{"role": "system", "content": system_prompt + "\n" + base_context}]

    if chat_history:
        for msg in chat_history[:-1]:
            messages.append({"role": msg["role"], "content": msg["content"]})

    if user_question:
        messages.append({"role": "user", "content": user_question})
    else:
        messages.append({"role": "user", "content": """Analyze this dataset and provide:
1. 3-5 key business insights
2. Any anomalies or data quality issues
3. 2-3 actionable business recommendations
Be specific and reference actual numbers."""})

    response = client.chat.completions.create(
        model="llama-3.1-8b-instant",
        messages=messages,
        max_tokens=1024
    )

    return response.choices[0].message.content