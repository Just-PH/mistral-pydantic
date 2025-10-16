from pydantic import BaseModel, Field


class QAResponse(BaseModel):
    """Modèle de réponse structurée pour l'agent Mistral."""

    question: str = Field(..., description="La question posée à l'assistant.")
    answer: str = Field(..., description="La réponse concise et correcte donnée par le modèle.")

    class Config:
        json_schema_extra = {
            "example": {
                "question": "Quelle est la capitale du Japon ?",
                "answer": "Tokyo."
            }
        }
