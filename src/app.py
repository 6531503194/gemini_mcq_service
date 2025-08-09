from flask import Flask, request, jsonify
import json
from gemini_client import get_gemini_analysis_with_retry

app = Flask(__name__)

def clean_response(response_text: str) -> str:

    lines = response_text.strip().splitlines()
    if lines and lines[0].startswith("```"):
        lines = lines[1:]
    if lines and lines[-1].startswith("```"):
        lines = lines[:-1]
    return "\n".join(lines).strip()

@app.route('/analyze', methods=['POST'])
def analyze():
    data = request.get_json()
    if not data or "user_attempts" not in data:
        return jsonify({"error": "Missing 'user_attempts' field in JSON body"}), 400

    user_attempts = data["user_attempts"]

    prompt = f"""
IMPORTANT: Output ONLY valid JSON. Do NOT include any explanations, notes, or markdown code fences (```).

Given the user attempt data below, generate a JSON object named "practice_questions" containing only multiple-choice questions (MCQs) related to the user's incorrect answers.

Each MCQ should have:

- "question": question text,
- "choices": object with keys "a", "b", "c", "d" and their respective option texts,
- "answer": the correct option letter.

Format your entire response as a single JSON object, for example:

{{
  "practice_questions": [
    {{
      "question": "Which data structure follows FIFO?",
      "choices": {{
        "a": "Stack",
        "b": "Queue",
        "c": "Linked List",
        "d": "Tree"
      }},
      "answer": "b"
    }}
  ]
}}

Here is the user attempt data:

{json.dumps(user_attempts, indent=2)}
"""

    try:
        response_text = get_gemini_analysis_with_retry(prompt)
    except Exception as e:
        return jsonify({"error": f"Gemini API call failed: {str(e)}"}), 500

    print("Raw Gemini response:", response_text)

    cleaned_text = clean_response(response_text)
    try:
        practice_questions_json = json.loads(cleaned_text)
    except json.JSONDecodeError as e:
        return jsonify({
            "error": "Failed to parse Gemini response as JSON.",
            "parse_error": str(e),
            "raw_response": response_text
        }), 500

    return jsonify(practice_questions_json)

if __name__ == '__main__':
    app.run(port=5000, debug=True)
