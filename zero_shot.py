
from llm_client import get_llm_response


def run():

    user_prompt = """
    Classify this restaurant review as Positive or Negative.

    Review:
    The food was amazing, and the service was excellent.
    I had a great time!

    Return only the category.
    """

    messages = [
        {
            "role": "user",
            "content": user_prompt
        }
    ]

    response = get_llm_response(messages, temperature=0.7)

    print("\nZero-Shot Result:")
    print(response)
