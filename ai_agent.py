from groq import Groq
from dotenv import load_dotenv
import os

from config import MODEL_NAME

load_dotenv()

client = Groq(
    api_key=os.getenv("GROQ_API_KEY")
)


def generate_code(prompt):
    response = client.chat.completions.create(
        model=MODEL_NAME,
        messages=[
            {
                "role": "system",
                "content": (
                    "You are a Python coding assistant. "
                    "Generate only simple Python code. "
                    "Use variables, numbers, strings, "
                    "arithmetic, comparisons, print(), "
                    "if/else and for loops using range(). "
                    "Do not use imports, functions, classes, "
                    "try/except, while loops, file access, "
                    "network access or operating-system commands. "
                    "Do not include Markdown code fences."
                )
            },
            {
                "role": "user",
                "content": prompt
            }
        ],
        temperature=0.2
    )

    return response.choices[0].message.content.strip()


def fix_code(code, error):
    response = client.chat.completions.create(
        model=MODEL_NAME,
        messages=[
            {
                "role": "system",
                "content": (
                    "Fix the Python code using only variables, "
                    "numbers, strings, arithmetic, comparisons, "
                    "print(), if/else and for loops using range(). "
                    "Do not use imports, functions, classes, "
                    "try/except, while loops or external access. "
                    "Return only Python code without Markdown."
                )
            },
            {
                "role": "user",
                "content": f"Code:\n{code}\n\nError:\n{error}"
            }
        ],
        temperature=0.2
    )

    return response.choices[0].message.content.strip()