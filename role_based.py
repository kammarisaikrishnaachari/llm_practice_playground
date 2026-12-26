
from llm_client import get_llm_response


def run():

    system_prompt = """
    You are a Senior AI Agentic Developer
    with 10 years of industry experience.

    Explain technical concepts using:
    1. Simple English
    2. Real-world examples
    3. Practical Python code
    """

    user_prompt = """
    Explain how multi agents work internally in AI systems.
    """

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

    response = get_llm_response(messages, temperature=0.7)

    print("\nRole-Based Prompting Result:")
    print(response)

