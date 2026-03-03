from openai import OpenAI
import json
from prompts import SYSTEM_PROMPT

client = OpenAI(api_key="Your Key")

def evaluate_answer(question, answer):
    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": f"Question: {question}\nAnswer: {answer}"}
        ],
        temperature=0
    )

    return json.loads(response.choices[0].message.content)