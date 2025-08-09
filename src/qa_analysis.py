import json

def format_prompt_from_json(file_path):
    with open(file_path, 'r', encoding='utf-8') as f:
        user_attempt_data = json.load(f)
    user_attempts = json.dumps(user_attempt_data["user_attempts"], indent=2)

    prompt = f"""
Given the user attempt data below, generate a JSON object named "practice_questions" containing only multiple-choice questions (MCQs) related to the user's incorrect answers.

Each MCQ should have:

- "question": question text,
- "choices": object with keys "a", "b", "c", "d" and their respective option texts,
- "answer": the correct option letter.

Format your entire response as a JSON object, for example:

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

Do NOT include explanations, open-ended questions, or any text outside the JSON.

Here is the user attempt data:

{user_attempts}
"""
    return prompt
