
from llm_client import get_llm_response


def direct_approach():

    user_prompt = """
    Analyze the following customer feedback and prepare
    a business report.

    Feedback:
    1. Food quality was excellent.
    2. Delivery was very late.
    3. Packaging was damaged.
    4. Customer support was helpful.
    5. Prices were too expensive.

    Include sentiment, complaints and recommendations.
    """

    messages = [
        {
            "role": "user",
            "content": user_prompt
        }
    ]

    response = get_llm_response(messages, temperature=0)

    print("\nDirect Approach Result:")
    print(response)


def decomposed_approach():

    feedback = """
    1. Food quality was excellent.
    2. Delivery was very late.
    3. Packaging was damaged.
    4. Customer support was helpful.
    5. Prices were too expensive.
    """

    # Task 1: Sentiment analysis
    sentiment_prompt = f"""
    Analyze the sentiment of each customer feedback item.

    Feedback:
    {feedback}

    Return a short sentiment analysis.
    """

    sentiment = get_llm_response(
        [{"role": "user", "content": sentiment_prompt}],
        temperature=0
    )

    # Task 2: Identify complaints
    complaint_prompt = f"""
    Identify the main customer complaints.

    Feedback:
    {feedback}

    Return only the main complaints.
    """

    complaints = get_llm_response(
        [{"role": "user", "content": complaint_prompt}],
        temperature=0
    )

    # Task 3: Generate recommendations using previous results
    recommendation_prompt = f"""
    You are a business analyst.

    Based on the following sentiment analysis:
    {sentiment}

    And customer complaints:
    {complaints}

    Suggest three practical business improvements.

    Keep the recommendations concise.
    """

    recommendations = get_llm_response(
        [{"role": "user", "content": recommendation_prompt}],
        temperature=0
    )

    # Final report
    print("\nTask Decomposition Result")

    print("\n1. Sentiment Analysis:")
    print(sentiment)

    print("\n2. Customer Complaints:")
    print(complaints)

    print("\n3. Business Recommendations:")
    print(recommendations)
