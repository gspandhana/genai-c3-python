import os
import json

from dotenv import load_dotenv
from groq import Groq


# ============================================================
# 1. LOAD API KEY
# ============================================================

load_dotenv()

api_key = os.getenv("GROQ_API_KEY")

if not api_key:
    raise ValueError(
        "GROQ_API_KEY not found.\n"
        "Please add your API key to the .env file."
    )


# ============================================================
# 2. CREATE API CLIENT
# ============================================================

client = Groq(api_key=api_key)


# ============================================================
# 3. SYSTEM PROMPT
# teching rule to your child, how child has to behave infront of your guests..... guest can ask any questions 
# ============================================================

SYSTEM_PROMPT = """
You are an expert programming instructor.

Your job is to generate simple, correct, beginner-friendly
programs based on the user's requirements.

Make sure every generated program is:

- Complete and executable
- Properly formatted
- Correctly indented
- Easy to understand
- Appropriate for beginners
- Free from unnecessary code

For the code field:

- Return the actual source code
- Use proper line breaks
- Use correct indentation
- Do not include Markdown code fences
- Do not write ```python or ``` around the code
- Do not represent line breaks as literal \\n characters
"""


# ============================================================
# 4. PROMPT TEMPLATE
# ============================================================

PROMPT_TEMPLATE = """
Create a complete program based on the following requirement.

Programming language:
{language}

Student requirement:
{requirement}

The program should be simple and suitable for a beginner.

Also provide:
- A suitable title
- A short explanation
- Example input
- Example output

Return the answer using the required structured format.
"""


# ============================================================
# 5. STRUCTURED OUTPUT SCHEMA
# ============================================================

CODE_SCHEMA = {

    "type": "object",

    "properties": {

        "language": {
            "type": "string",
            "description": "Programming language used."
        },

        "title": {
            "type": "string",
            "description": "A suitable title for the program."
        },

        "code": {
            "type": "string",
            "description": (
                "Complete executable source code with proper "
                "line breaks and indentation. "
                "Do not include Markdown code fences."
            )
        },

        "explanation": {
            "type": "string",
            "description": "A simple explanation of how the program works."
        },

        "example_input": {
            "type": "string",
            "description": "Example input for the program."
        },

        "example_output": {
            "type": "string",
            "description": "Expected output for the example input."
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


# ============================================================
# 6. GET USER INPUT
# ============================================================

print("=" * 60)
print("                 AI CODE GENERATOR")
print("=" * 60)

language = input(
    "\nEnter programming language: "
).strip()

requirement = input(
    "Describe the program you want: "
).strip()


# ============================================================
# 7. VALIDATE USER INPUT
# ============================================================

if not language:
    raise ValueError("Programming language cannot be empty.")

if not requirement:
    raise ValueError("Program requirement cannot be empty.")


# ============================================================
# 8. CREATE PROMPT FROM TEMPLATE
# ============================================================

prompt = PROMPT_TEMPLATE.format(
    language=language,
    requirement=requirement
)


# ============================================================
# 9. CALL THE GROQ LLM API
# ============================================================

try:

    response = client.chat.completions.create(

        model="openai/gpt-oss-20b",

        messages=[
            {
                "role": "system",
                "content": SYSTEM_PROMPT
            },
            {
                "role": "user",
                "content": prompt
            }
        ],

        # ====================================================
        # STRUCTURED OUTPUT
        # ====================================================

        response_format={
            "type": "json_schema",

            "json_schema": {
                "name": "code_generation",

                "strict": True,

                "schema": CODE_SCHEMA
            }
        }
    )

except Exception as e:

    print("\nError while calling the Groq API:")
    print(e)

    raise SystemExit


# ============================================================
# 10. EXTRACT RESPONSE CONTENT
# ============================================================

content = response.choices[0].message.content

if not content:
    raise ValueError("The LLM returned an empty response.")


# ============================================================
# 11. CONVERT JSON RESPONSE TO PYTHON DICTIONARY
# ============================================================

try:

    result = json.loads(content)

except json.JSONDecodeError:

    print("\nThe model returned invalid JSON.")
    print("Raw response:")
    print(content)

    raise SystemExit


# ============================================================
# 12. CLEAN GENERATED CODE
# ============================================================

code = result["code"]

# Convert escaped newline characters into real line breaks
code = code.replace("\\n", "\n")

# Convert escaped tabs into real tabs
code = code.replace("\\t", "\t")

# Remove accidental Markdown code fences
code = code.replace("```python", "")
code = code.replace("```Python", "")
code = code.replace("```", "")

# Remove unnecessary spaces at the beginning/end
code = code.strip()


# ============================================================
# 13. DISPLAY GENERATED PROGRAM
# ============================================================

print("\n")
print("=" * 60)
print("                 GENERATED PROGRAM")
print("=" * 60)

print("\nLanguage:")
print("-" * 60)
print(result["language"])

print("\nTitle:")
print("-" * 60)
print(result["title"])

print("\nGenerated Code:")
print("-" * 60)
print(code)

print("\nExplanation:")
print("-" * 60)
print(result["explanation"])

print("\nExample Input:")
print("-" * 60)
print(result["example_input"])

print("\nExample Output:")
print("-" * 60)
print(result["example_output"])

print("\n" + "=" * 60)
print("              END OF GENERATION")
print("=" * 60)