
from llm_client import get_llm_response


def direct_prompting():

    user_prompt = """
    A company has 120 employees.

    20% of employees are developers.

    25% of the developers work on AI projects.

    How many developers work on AI projects?

    Give the final answer.
    """

    messages = [
        {
            "role": "user",
            "content": user_prompt
        }
    ]

    response = get_llm_response(messages, temperature=0)

    print("\nDirect Prompting Result:")
    print(response)


def reasoning_prompting():

    user_prompt = """
    Solve the following problem systematically.

    Problem:
    A company has 120 employees.

    20% of employees are developers.

    25% of the developers work on AI projects.

    Instructions:
    1. Identify the total number of employees.
    2. Calculate the number of developers.
    3. Calculate how many developers work on AI projects.
    4. Show the calculations briefly.
    5. Provide the final answer clearly.

    Do not provide unnecessary explanations.
    """

    messages = [
        {
            "role": "user",
            "content": user_prompt
        }
    ]

    response = get_llm_response(messages, temperature=0)

    print("\nReasoning Workflow Result:")
    print(response)

