"""
Day 007 - AI Git Commit Writer
src/commit_writer.py

Uses OpenAI to generate Conventional Commits based on a git diff.
"""

import os
import sys

import openai
from dotenv import load_dotenv

load_dotenv()

def generate_commit_options(diff: str, num_options: int = 3) -> list[str]:
    """Sends the diff to OpenAI and asks for multiple commit options."""
    key = os.getenv("OPENAI_API_KEY")
    if not key:
        print("Error: OPENAI_API_KEY not set in environment.")
        sys.exit(1)
        
    client = openai.OpenAI(api_key=key)
    
    # Truncate diff to prevent token explosion
    max_chars = 10000
    if len(diff) > max_chars:
        print("⚠️ Diff is too large. Truncating for AI context...")
        diff = diff[:max_chars] + "\n...[TRUNCATED]"
        
    prompt = (
        "You are an expert developer. Read the following git diff and generate "
        f"{num_options} distinct commit messages.\n"
        "Rules:\n"
        "1. You MUST strictly follow the Conventional Commits specification (e.g., feat:, fix:, chore:, refactor:, docs:).\n"
        "2. Keep the message to a single line, under 72 characters.\n"
        "3. Focus on the 'why' and 'what', not just 'how'.\n"
        "4. Output ONLY the commit messages, one per line. Do not number them or add markdown.\n\n"
        f"DIFF:\n{diff}"
    )
    
    print(f"🤖 Asking AI to generate {num_options} commit options...")
    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "system", "content": "You are a Git commit message generator."},
            {"role": "user", "content": prompt},
        ],
        temperature=0.3,
        max_tokens=200,
    )
    
    raw = response.choices[0].message.content.strip()
    return [line.strip() for line in raw.splitlines() if line.strip()]
