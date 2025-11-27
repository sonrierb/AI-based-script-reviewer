import os
import pathlib
from typing import Dict
import requests
from bs4 import BeautifulSoup
from dotenv import load_dotenv
from groq import Groq

# Load .env
env_path = pathlib.Path(__file__).parent / ".env"
load_dotenv(env_path)

GROQ_API_KEY = os.getenv("GROQ_API_KEY")
if not GROQ_API_KEY:
    raise ValueError("GROQ_API_KEY missing in .env or environment variables.")

client = Groq(api_key=GROQ_API_KEY)
LLM_MODEL = os.getenv("LLM_MODEL", "llama-3.1-8b-instant")

# -------------------------
# LLM helper (Groq Chat API)
# -------------------------
def call_llm(prompt: str, max_tokens: int = 1500) -> str:
    response = client.chat.completions.create(
        model=LLM_MODEL,
        messages=[
            {"role": "system", "content": "You are a helpful AI content reviewer."},
            {"role": "user", "content": prompt}
        ],
        max_tokens=max_tokens
    )
    # Extract output text from first choice
    return response.choices[0].message.content

# -------------------------
# Helper: Fetch reference text
# -------------------------
def get_reference_text(url: str) -> str:
    if not url:
        return "No reference provided."
    try:
        response = requests.get(url, timeout=5)
        response.raise_for_status()
        soup = BeautifulSoup(response.text, "html.parser")
        return soup.get_text()[:3000]
    except:
        return "Reference not available."

# -------------------------
# Agent 1: Script Review
# -------------------------
def script_review_agent(data: Dict) -> str:
    script, title, reference = data.get("script", ""), data.get("title", ""), data.get("reference", "")
    reference_text = get_reference_text(reference)
    prompt = f"""
You are a content AI reviewer.

Title: {title}
Reference: {reference_text}
Script:
{script}

TASKS:
- Review script for grammar, clarity, tone, and correctness.
- Make corrections directly.
- Add comments if needed.
- Compare with reference.
- If good, respond: "APPROVED ✅", else suggest fixes.
"""
    return call_llm(prompt)

# -------------------------
# Agent 2: Title Suggestion
# -------------------------
def title_suggestion_agent(data: Dict) -> str:
    title = data.get("title", "")
    prompt = f"""
You are an AI content expert.
The current project title is: "{title}"

1. Is this title clear and appropriate for beginners?
2. If not, suggest 2 better alternatives.

Output clearly.
"""
    return call_llm(prompt, max_tokens=200)

# -------------------------
# Agent 3: Metadata Optimizer
# -------------------------
def metadata_agent(data: Dict) -> str:
    description = data.get("description", "")
    tags = data.get("tags", "")
    prompt = f"""
You are an AI assistant for optimizing video metadata.

Description: {description}
Tags: {tags}

Suggest:
1. Better tags if needed.
2. Improved description (1-2 sentences) if it lacks clarity or depth.
"""
    return call_llm(prompt, max_tokens=200)

# -------------------------
# Multi-agent pipeline
# -------------------------
agents = {
    "script_reviewer": script_review_agent,
    "title_checker": title_suggestion_agent,
    "metadata_optimizer": metadata_agent,
}

def run_multi_agent_pipeline(data: Dict) -> Dict:
    results = {}
    results["script_review"] = agents["script_reviewer"](data)
    results["title_suggestion"] = agents["title_checker"](data)
    results["metadata_enhancement"] = agents["metadata_optimizer"](data)
    return results

# -------------------------
# If run as script
# -------------------------
if __name__ == "__main__":
    print("model.py loaded. Use run_multi_agent_pipeline(data)")
