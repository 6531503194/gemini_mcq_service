import json
from gemini_client import get_gemini_analysis_with_retry
from qa_analysis import format_prompt_from_json

def main():
    prompt = format_prompt_from_json("../data/sample_qa.json")
    response_text = get_gemini_analysis_with_retry(prompt)

    print("Raw response from Gemini:\n", response_text)

    try:
        practice_questions_json = json.loads(response_text)
    except json.JSONDecodeError as e:
        print("Failed to parse Gemini response as JSON:", e)
        return

    if "practice_questions" not in practice_questions_json:
        print("No 'practice_questions' key found in Gemini response.")
        return

    print("\nParsed MCQs:")
    for idx, q in enumerate(practice_questions_json["practice_questions"], 1):
        print(f"Q{idx}: {q['question']}")
        for key, choice in q["choices"].items():
            print(f"  {key}) {choice}")
        print(f"Answer: {q['answer']}\n")

    # Save JSON output for later use
    with open("../data/mcq_output.json", "w", encoding='utf-8') as f:
        json.dump(practice_questions_json, f, indent=2)

if __name__ == "__main__":
    main()
