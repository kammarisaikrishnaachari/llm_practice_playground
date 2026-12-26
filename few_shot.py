
from llm_client import get_llm_response


def run():

    user_prompt = """
    Classify restaurant reviews as Positive or Negative.

    Example 1:
    Review: Amazing food and excellent service.
    Sentiment: Positive

    Example 2:
    Review: Very bad food and rude staff.
    Sentiment: Negative

    Example 3:
    Review: Delicious dishes and friendly staff.
    Sentiment: Positive

    Now classify:

    Review: The restaurant was disappointing.
    Sentiment:
    """

    messages = [
        {
            "role": "user",
            "content": user_prompt
        }
    ]

    response = get_llm_response(messages, temperature=0.7)

    print("\nFew-Shot Result:")
    print(response)
