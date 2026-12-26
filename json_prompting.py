
import json
from llm_client import get_llm_response


def run():

    # Step 1: Define the user prompt
    user_prompt = """
    Analyze the following restaurant review.

    Review:
    The food was excellent, but delivery was late.
    The packaging was also damaged.

    Return the result in JSON format with these fields:
    - sentiment
    - food_quality
    - delivery
    - packaging
    - reason

    Rules:
    1. Return only valid JSON.
    2. Do not include markdown code blocks.
    3. Use string values for all fields.
    """

    # Step 2: Prepare messages
    messages = [
        {
            "role": "user",
            "content": user_prompt
        }
    ]

    # Step 3: Call LLM
    response = get_llm_response(messages, temperature=0, response_format="json")

    print("\nRaw LLM Response:")
    print(response)

    # Step 4: Convert JSON string into Python dictionary
    try:

        result = json.loads(response)

        # Step 5: Access JSON fields
        print("\nParsed JSON Result:")

        print("Sentiment:", result["sentiment"])
        print("Food Quality:", result["food_quality"])
        print("Delivery:", result["delivery"])
        print("Packaging:", result["packaging"])
        print("Reason:", result["reason"])

    except json.JSONDecodeError:
        print("\nError: LLM returned invalid JSON.")

    except KeyError as error:
        print("\nMissing JSON field:", error)
