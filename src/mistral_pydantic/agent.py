import json
import ollama
from pydantic import ValidationError
from mistral_pydantic.models import QAResponse


def generate_structured_answer(question: str) -> QAResponse:
    """
    Appelle Mistral (via Ollama) et tente de parser la réponse en JSON conforme à QAResponse.
    Si la réponse n'est pas un JSON valide, renvoie un fallback.
    """
    system_prompt = """
    Tu es un assistant structuré.
    Tu dois toujours répondre en JSON valide respectant le format suivant :
    {
        "question": "<question posée>",
        "answer": "<réponse concise et correcte>"
    }
    Ne renvoie que du JSON, sans texte additionnel.
    """

    response = ollama.chat(
        model="mistral:7b-instruct",
        messages=[
            {"role": "system", "content": system_prompt.strip()},
            {"role": "user", "content": question.strip()},
        ],
    )

    raw_output = response["message"]["content"]

    try:
        data = json.loads(raw_output)
        validated = QAResponse(**data)
        return validated
    except (json.JSONDecodeError, ValidationError):
        return QAResponse(question=question, answer=raw_output.strip())


if __name__ == "__main__":
    test_question = "Donne-moi la capitale du Japon."
    result = generate_structured_answer(test_question)
    print(result.model_dump_json(indent=2, ensure_ascii=False))
