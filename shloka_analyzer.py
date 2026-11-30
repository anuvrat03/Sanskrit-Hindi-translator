import os
import requests
from indic_transliteration import sanscript
from indic_transliteration.sanscript import transliterate

OPENROUTER_URL = "https://openrouter.ai/api/v1/chat/completions"

# --- PASTE YOUR SANSKRIT SHLOKA INSIDE THE TRIPLE QUOTES BELOW ---
SHLOKA_TEXT = """
ॐ असतो मा सद्गमय । तमसो मा ज्योतिर्गमय । मृत्योर्मामृतं गमय ॥
"""


def analyze_shloka(shloka_text: str, model: str = "google/gemini-2.5-flash") -> dict:
    api_key = os.environ.get("OPENROUTER_API_KEY")
    if not api_key:
        raise ValueError("Missing OPENROUTER_API_KEY secret in GitHub Settings.")

    clean_text = " ".join(shloka_text.strip().split())
    iast = transliterate(clean_text, sanscript.DEVANAGARI, sanscript.IAST)

    prompt = f"""
Analyze this Sanskrit shloka or hymn:
{clean_text}

Provide:
1. Accurate Hindi Translation (हिंदी अर्थ)
2. Original Source Citation (Purana or scripture name, adhyaya/chapter, and shloka/verse number if known). If uncertain or shared across multiple texts/editions, state that clearly rather than guessing.

Format with exact headings:
Hindi Translation:
Source Citation:
"""

    headers = {
        "Authorization": f"Bearer {api_key}",
        "Content-Type": "application/json",
    }
    payload = {
        "model": model,
        "messages": [{"role": "user", "content": prompt}],
    }

    response = requests.post(OPENROUTER_URL, headers=headers, json=payload, timeout=60)
    response.raise_for_status()
    data = response.json()
    content = data["choices"][0]["message"]["content"].strip()

    return {
        "original": clean_text,
        "iast": iast,
        "analysis": content,
    }


if __name__ == "__main__":
    result = analyze_shloka(SHLOKA_TEXT)
    print("=== ORIGINAL ===")
    print(result["original"])
    print("\n=== TRANSLITERATION (IAST) ===")
    print(result["iast"])
    print("\n=== TRANSLATION & CITATION ===")
    print(result["analysis"])
