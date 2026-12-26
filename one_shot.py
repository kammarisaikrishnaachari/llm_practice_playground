
from llm_client import get_llm_response


def run():

    user_prompt = """
    Classify restaurant reviews as Positive or Negative.

    Example:

    Review: The food was terrible and service was poor.
    Sentiment: Negative

    Now classify this review:

    Review: The food was amazing, and the service was excellent.
    Sentiment:
    """

    messages = [
        {
            "role": "user",
            "content": user_prompt
        }
    ]

    response = get_llm_response(messages, temperature=0.7)

    print("\nOne-Shot Result:")
    print(response)
