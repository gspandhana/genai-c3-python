import os
import json

from dotenv import load_dotenv
from groq import Groq


# =========================================================
# 1. LOAD ENVIRONMENT VARIABLES
# =========================================================

load_dotenv()

api_key = os.getenv("GROQ_API_KEY")

if not api_key:
    raise ValueError(
        "GROQ_API_KEY not found. "
        "Please add your API key to the .env file."
    )


# =========================================================
# 2. CREATE THE API CLIENT
# =========================================================

client = Groq(api_key=api_key)


# =========================================================
# 3. CREATE A PROMPT TEMPLATE
# =========================================================

PROMPT_TEMPLATE = """
You are an expert programming instructor.

Generate a simple, correct and beginner-friendly
program based on the student's requirement.

Student requirement:
{requirement}

Programming language:
{language}

Return the result using the required JSON structure.

The response must contain:

- language
- title
- code
- explanation
- example_input
- example_output
"""


# =========================================================
# 4. GET INPUT FROM THE USER
# =========================================================

print("=" * 60)
print("             AI CODE GENERATOR")
print("=" * 60)

language = input(
    "\nEnter programming language: "
)

requirement = input(
    "Describe the program you want: "
)


# =========================================================
# 5. FILL THE PROMPT TEMPLATE
# =========================================================

prompt = PROMPT_TEMPLATE.format(
    language=language,
    requirement=requirement
)


# =========================================================
# 6. CALL THE GROQ LLM API
# =========================================================

response = client.chat.completions.create(

    model="openai/gpt-oss-20b",

    messages=[
        {
            "role": "system",
            "content": (
                "You are an expert programming "
                "instructor."
            )
        },
        {
            "role": "user",
            "content": prompt
        }
    ],

    # =====================================================
    # 7. STRUCTURED OUTPUT
    # =====================================================

    response_format={
        "type": "json_schema",

        "json_schema": {
            "name": "code_generation",

            "strict": True,

            "schema": {
                "type": "object",

                "properties": {

                    "language": {
                        "type": "string"
                    },

                    "title": {
                        "type": "string"
                    },

                    "code": {
                        "type": "string"
                    },

                    "explanation": {
                        "type": "string"
                    },

                    "example_input": {
                        "type": "string"
                    },

                    "example_output": {
                        "type": "string"
                    }
                },

                "required": [
                    "language",
                    "title",
                    "code",
                    "explanation",
                    "example_input",
                    "example_output"
                ],

                "additionalProperties": False
            }
        }
    }
)


# =========================================================
# 8. EXTRACT THE STRUCTURED RESPONSE
# =========================================================

result = json.loads(
    response.choices[0].message.content
)


# =========================================================
# 9. DISPLAY THE RESULT
# =========================================================

print("\n")
print("=" * 60)
print("                 GENERATED PROGRAM")
print("=" * 60)

print("\nLanguage:")
print(result["language"])

print("\nTitle:")
print(result["title"])

print("\nGenerated Code:")
print("-" * 60)
print(result["code"])

print("\nExplanation:")
print(result["explanation"])

print("\nExample Input:")
print(result["example_input"])

print("\nExample Output:")
print(result["example_output"])

print("\n" + "=" * 60)