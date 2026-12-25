"""
ai.py - ask an AI model questions about my countries data.
"""

from openai import OpenAI, OpenAIError

BASE_URL = "https://api.groq.com/openai/v1"
MODEL = "openai/gpt-oss-120b"

SYSTEM_PROMPT = (
    "You are a careful data assistant inside a small app. Answer using only the "
    "summary of the dataset. If the summary does not contain the answer, say so. "
    "Keep answers short."
)


def build_data_summary(df):
    """A short text about the data. We do not send the whole table."""
    lines = [f"The dataset has {len(df)} rows and these columns: {', '.join(df.columns)}."]
    lines.append(df.select_dtypes("number").describe().round(2).to_string())
    if "region" in df.columns:
        lines.append("Rows per region: " + df["region"].value_counts().to_string())
    lines.append(df.head().to_string(index=False))
    return "\n".join(lines)


def ask_ai(question, df, api_key=None, history=None):
    """Send the summary, the old chat and the question. Returns text."""
    if not api_key:
        return "No API key found."
    client = OpenAI(api_key=api_key, base_url=BASE_URL)
    messages = [{"role": "system", "content": SYSTEM_PROMPT},
                {"role": "system", "content": build_data_summary(df)}]
    messages += history or []
    messages.append({"role": "user", "content": question})
    try:
        response = client.chat.completions.create(model=MODEL, messages=messages,
                                                  temperature=0.2)
    except OpenAIError as error:
        return f"The AI service returned an error: {error}"
    return response.choices[0].message.content