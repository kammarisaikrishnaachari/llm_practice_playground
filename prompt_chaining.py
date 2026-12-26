
from llm_client import get_llm_response


def run():

    # Original customer feedback
    feedback = """
    1. The food was excellent.
    2. Delivery was very late.
    3. Packaging was damaged.
    4. Customer support was helpful.
    """

    # CHAIN 1: Analyse customer feedback
    analysis_prompt = f"""
    Analyse the following customer feedback.

    Feedback:
    {feedback}

    Identify:
    1. Positive feedback
    2. Negative feedback
    3. Overall sentiment

    Provide a concise analysis.
    """

    analysis = get_llm_response(
        [{"role": "user", "content": analysis_prompt}],
        temperature=0
    )

    print("\n--- CHAIN 1: CUSTOMER ANALYSIS ---")
    print(analysis)

    # CHAIN 2: Generate recommendations
    recommendation_prompt = f"""
    You are a business improvement consultant.

    Based on this customer analysis:

    {analysis}

    Suggest three practical improvements
    the restaurant should implement.

    Keep the recommendations specific.
    """

    recommendations = get_llm_response(
        [{"role": "user", "content": recommendation_prompt}],
        temperature=0
    )

    print("\n--- CHAIN 2: RECOMMENDATIONS ---")
    print(recommendations)

    # CHAIN 3: Generate final report
    report_prompt = f"""
    You are a business report writer.

    Prepare a final customer feedback report
    using the following information.

    Original feedback:
    {feedback}

    Customer analysis:
    {analysis}

    Recommendations:
    {recommendations}

    Include:
    1. Executive summary
    2. Key findings
    3. Improvement recommendations

    Do not introduce unsupported facts.
    """

    final_report = get_llm_response(
        [{"role": "user", "content": report_prompt}],
        temperature=0
    )

    print("\n--- CHAIN 3: FINAL BUSINESS REPORT ---")
    print(final_report)

