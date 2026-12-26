
from llm_client import get_llm_response


def run():

    # Step 1: Define the instruction-based prompt
    system_prompt = """
    You are a customer feedback analysis assistant.

    Your task is to analyze customer reviews.

    Follow these instructions:
    1. Identify the sentiment.
    2. Identify the main issue.
    3. Suggest one improvement.
    """

    # Step 2: Define the customer review
    user_prompt = """
    Review:
    The food was good, but the delivery was very late.
    The packaging was also damaged.
    """

    # Step 3: Define messages
    messages = [
        {
            "role": "system",
            "content": system_prompt
        },
        {
            "role": "user",
            "content": user_prompt
        }
    ]

    # Step 4: Call LLM
    response = get_llm_response(messages, temperature=0)

    # Step 5: Display response
    print("\nInstruction-Based Result:")
    print(response)


def run_with_constraints():

    # Step 1: Define strict instructions and constraints
    system_prompt = """
    You are a customer feedback classification assistant.

    Instructions:
    1. Analyze the customer review.
    2. Identify the sentiment.

    Constraints:
    1. Return only Positive, Negative, or Neutral.
    2. Do not provide an explanation.
    3. Do not include any additional text.
    """

    # Step 2: Define review
    user_prompt = """
    Review:
    The food was good, but the delivery was very late.
    """

    # Step 3: Prepare messages
    messages = [
        {
            "role": "system",
            "content": system_prompt
        },
        {
            "role": "user",
            "content": user_prompt
        }
    ]

    # Step 4: Call LLM
    response = get_llm_response(messages, temperature=0)

    # Step 5: Display response
    print("\nConstraint-Based Result:")
    print(response)