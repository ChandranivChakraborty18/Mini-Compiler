import requests

GROQ_MODEL = "openai/gpt-oss-20b"
GROQ_URL = "https://api.groq.com/openai/v1/chat/completions"


def explain_error(source_code, error, api_key):
    if api_key is None or api_key == "":
        return "AI explainer is off. Add your GROQ_API_KEY to turn it on (see README)."

    prompt = (
        "You are helping a beginner student. They wrote code in a tiny language.\n"
        "Rules of the language: statements are 'name = expression;' or 'print expression;'. "
        "Only whole numbers, variables, + - * / and brackets are allowed.\n\n"
        "Their code:\n" + source_code + "\n\n"
        "The compiler said: " + str(error) + "\n\n"
        "In 3 short bullet points and very simple words: what went wrong, why, "
        "and then show the corrected code."
    )

    headers = {
        "Authorization": "Bearer " + api_key,
        "Content-Type": "application/json",
    }
    body = {
        "model": GROQ_MODEL,
        "messages": [{"role": "user", "content": prompt}],
        "temperature": 0.2,
    }

    try:
        response = requests.post(GROQ_URL, headers=headers, json=body, timeout=30)
        data = response.json()
        if response.status_code != 200:
            return "AI explainer failed: " + str(data)
        return data["choices"][0]["message"]["content"]
    except Exception as problem:
        return "Could not reach the AI explainer: " + str(problem)
