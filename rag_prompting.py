
from llm_client import get_llm_response
import re


# Step 1: Create a small knowledge base
documents = [
    {
        "id": 1,
        "content": """
        Refund Policy:
        Customers can request a refund within 7 days.
        Products must be unused and in original packaging.
        Refunds are processed within 5 business days.
        """
    },
    {
        "id": 2,
        "content": """
        Delivery Policy:
        Standard delivery takes 3 to 5 business days.
        Express delivery takes 1 to 2 business days.
        """
    },
    {
        "id": 3,
        "content": """
        Replacement Policy:
        Damaged products can be reported within 24 hours.
        Eligible damaged products can be replaced.
        """
    }
]


# Step 2: Retrieve relevant documents
def retrieve_documents(user_question):

    question_words = set(re.findall(
        r"\b\w+\b",
        user_question.lower()
    ))

    scored_documents = []

    for document in documents:

        document_words = set(re.findall(
            r"\b\w+\b",
            document["content"].lower()
        ))

        score = len(question_words.intersection(document_words))

        if score > 0:
            scored_documents.append((score, document))

    # Sort documents by relevance score
    scored_documents.sort(
        key=lambda item: item[0],
        reverse=True
    )

    # Return the top 2 relevant documents
    return [
        document for score, document in scored_documents[:2]
    ]


def run(user_question=None):

    # Streamlit can pass a question; CLI users are prompted interactively.
    if user_question is None:
        user_question = input("\\nAsk a company policy question: ")

    # Step 4: Retrieve relevant information
    retrieved_documents = retrieve_documents(user_question)

    if not retrieved_documents:
        print("\nNo relevant information found.")
        return

    # Step 5: Combine retrieved documents
    context = "\n\n".join(
        document["content"]
        for document in retrieved_documents
    )

    print("\nRetrieved Context:")
    print(context)

    # Step 6: Augment the prompt with retrieved context
    prompt = f"""
    You are a company customer support assistant.

    Use only the following retrieved information
    to answer the customer's question.

    Retrieved Context:
    {context}

    Customer Question:
    {user_question}

    Instructions:
    1. Answer using the retrieved information only.
    2. Do not invent company policies.
    3. If the answer is unavailable in the context,
       clearly say that the information is not available.
    4. Give a concise answer.
    """

    # Step 7: Send augmented prompt to LLM
    response = get_llm_response(
        [{"role": "user", "content": prompt}],
        temperature=0
    )

    # Step 8: Display answer
    print("\nRAG-Based Answer:")
    print(response)