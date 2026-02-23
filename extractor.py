import json
import google.generativeai as genai
from dotenv import dotenv_values
from prompts import *

config = dotenv_values(".env")

genai.configure(api_key=config.get("GEMINI_API_KEY"))

MODEL_ID = "gemini-2.5-flash-lite"

model = genai.GenerativeModel(MODEL_ID)


def extract_with_llm(text, doc_type):

    prompt_map = {
        "PO": PO_PROMPT,
        "INVOICE": INVOICE_PROMPT,
        "DIF": DIF_PROMPT,
        "CONSIGNMENT_NOTE": CONSIGNMENT_PROMPT
    }

    prompt = f"""
{prompt_map[doc_type]}

DOCUMENT TEXT:
{text}

IMPORTANT:
- Return ONLY JSON
- No explanation
- No extra text
"""

    response = model.generate_content(
        prompt,
        generation_config={
            "temperature": 0
        }
    )

    output_text = response.text.strip()

    # 🔧 Clean JSON (important for Gemini)
    if output_text.startswith("```"):
        output_text = output_text.replace("```json", "").replace("```", "").strip()

    try:
        return json.loads(output_text)
    except Exception as e:
        print("JSON Error:", e)
        print("Raw Output:", output_text)

        # Retry fix
        return fix_json(output_text)


def fix_json(bad_json):

    fix_prompt = f"""
Fix this JSON and return ONLY valid JSON:

{bad_json}
"""

    response = model.generate_content(
        fix_prompt,
        generation_config={"temperature": 0}
    )

    fixed_text = response.text.strip()

    if fixed_text.startswith("```"):
        fixed_text = fixed_text.replace("```json", "").replace("```", "").strip()

    return json.loads(fixed_text)