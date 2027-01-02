
from llm_generation.save_answer import save_answer

from datetime import datetime, timezone
from llm_generation.api_manager import GeminiAPI


# Create the API object
llm = GeminiAPI()


def generate_primary_answer(question):
    """
    Generate the primary answer for a user's question.
    """

    if not isinstance(question, str) or not question.strip():
        raise ValueError("Please provide a valid question.")

    answer = llm.generate_response(question.strip())

    result = {
        "question": question.strip(),
        "primary_answer": answer,
        "model": llm.model,
        "generated_at": datetime.now(timezone.utc).isoformat()
    }


    save_answer(
        question=question.strip(),
        answer=answer,
        metadata={"model": llm.model}
    )

    return result


# Test the function
if __name__ == "__main__":

    user_question = input("Enter your question: ")

    try:
        result = generate_primary_answer(user_question)


    except Exception as error:
        print(f"Error: {error}")
