
from llm_client import get_llm_response


def run():

    # Step 1: Define business context
    context = """
    Company Name: ABC Electronics

    Return Policy:
    1. Customers can return products within 7 days.
    2. Products must be unused and in original packaging.
    3. Refunds will be processed within 5 business days.
    4. Damaged products can be reported within 24 hours.
    """

    # Step 2: Define user question
    user_prompt = """
    Can I return my laptop after 10 days?
    """

    # Step 3: Combine context and question
    prompt = f"""
    Use the following company information to answer the question.

    Company Context:
    {context}

    Customer Question:
    {user_prompt}

    Instructions:
    - Answer based only on the provided context.
    - Do not invent company policies.
    - If the answer is not available in the context,
      clearly mention that.
    """

    # Step 4: Prepare messages
    messages = [
        {
            "role": "user",
            "content": prompt
        }
    ]

    # Step 5: Call LLM
    response = get_llm_response(messages, temperature=0)

    # Step 6: Display response
    print("\nContextual Prompting Result:")
    print(response)

