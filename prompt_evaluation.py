
from llm_client import get_llm_response
import re


# Test dataset: review and its expected sentiment
test_cases = [
    {
        "review": "The food was delicious and the staff were very friendly.",
        "expected": "Positive"
    },
    {
        "review": "The food was cold and the service was terrible.",
        "expected": "Negative"
    },
    {
        "review": "The restaurant opens at 9 AM and closes at 10 PM.",
        "expected": "Neutral"
    },
    {
        "review": "Amazing food and quick delivery. Very happy!",
        "expected": "Positive"
    },
    {
        "review": "I waited for 90 minutes and received the wrong order.",
        "expected": "Negative"
    },
    {
        "review": "I ordered two coffees and one sandwich.",
        "expected": "Neutral"
    }
]


# Prompt version A
PROMPT_A = """
Classify the sentiment of this customer review.

Review: {review}
"""


# Prompt version B
PROMPT_B = """
You are a sentiment classification assistant.

Classify the customer review into exactly one of these categories:
- Positive: The customer expresses satisfaction or happiness.
- Negative: The customer expresses dissatisfaction or complaints.
- Neutral: The review contains factual information without clear positive
  or negative sentiment.

Return only one word:
Positive, Negative, or Neutral.

Do not provide explanations.

Customer Review:
{review}
"""


def extract_prediction(response):
    response = response.strip().lower()

    # Accept only a single recognized sentiment in the response.
    labels = re.findall(r"\b(positive|negative|neutral)\b", response)

    unique_labels = set(labels)

    if len(unique_labels) == 1:
        return unique_labels.pop().capitalize()

    return "Invalid"


def evaluate_prompt(prompt_name, prompt_template):

    correct_predictions = 0
    total_cases = len(test_cases)

    print(f"\n===== Evaluating {prompt_name} =====")

    for index, test_case in enumerate(test_cases, start=1):

        review = test_case["review"]
        expected = test_case["expected"]

        user_prompt = prompt_template.format(review=review)

        messages = [
            {
                "role": "user",
                "content": user_prompt
            }
        ]

        response = get_llm_response(messages, temperature=0)

        predicted = extract_prediction(response)

        if predicted == expected:
            correct_predictions += 1

        print(f"\nTest Case: {index}")
        print(f"Review: {review}")
        print(f"Expected: {expected}")
        print(f"Predicted: {predicted}")

    accuracy = (correct_predictions / total_cases) * 100

    print(f"\n{prompt_name} Results")
    print(f"Correct Predictions: {correct_predictions}/{total_cases}")
    print(f"Accuracy: {accuracy:.2f}%")

    return accuracy


def run():

    accuracy_a = evaluate_prompt("Prompt A", PROMPT_A)

    accuracy_b = evaluate_prompt("Prompt B", PROMPT_B)

    print("\n===== PROMPT COMPARISON =====")

    print(f"Prompt A Accuracy: {accuracy_a:.2f}%")
    print(f"Prompt B Accuracy: {accuracy_b:.2f}%")

    if accuracy_b > accuracy_a:
        print("\nPrompt B performed better.")
    elif accuracy_a > accuracy_b:
        print("\nPrompt A performed better.")
    else:
        print("\nBoth prompts achieved the same accuracy.")
