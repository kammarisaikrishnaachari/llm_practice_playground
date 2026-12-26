
from llm_client import get_llm_response


def run(customer_name=None, product_name=None, review=None):

    # Step 1: Create a reusable prompt template
    prompt_template = """
    You are a customer feedback analyst.

    Analyze the following customer review.

    Customer Name: {customer_name}
    Product Name: {product_name}
    Customer Review: {review}

    Instructions:
    1. Identify the sentiment.
    2. Identify the main issue.
    3. Provide one recommendation.

    Keep the response concise.
    """

    # Step 2: Get dynamic input values
    if customer_name is None:
        customer_name = input("Enter customer name: ")
    if product_name is None:
        product_name = input("Enter product name: ")
    if review is None:
        review = input("Enter customer review: ")

    # Step 3: Replace template placeholders with actual values
    final_prompt = prompt_template.format(
        customer_name=customer_name,
        product_name=product_name,
        review=review
    )

    # Step 4: Prepare messages
    messages = [
        {
            "role": "user",
            "content": final_prompt
        }
    ]

    # Step 5: Call LLM
    response = get_llm_response(messages, temperature=0)

    # Step 6: Display result
    print("\nDynamic Prompting Result:")
    print(response)
