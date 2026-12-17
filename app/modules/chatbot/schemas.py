from pydantic import BaseModel, Field


class ChatMessage(BaseModel):
    """Single message in a chat conversation."""

    role: str = Field(..., examples=["user"])
    content: str = Field(..., min_length=1, examples=["Que signifie le statut en transit ?"])


class ChatbotAskRequest(BaseModel):
    """Request payload for the customer support chatbot."""

    question: str = Field(
        ...,
        min_length=2,
        max_length=1000,
        examples=["Que signifie le statut 'en transit' pour mon colis ?"],
    )
    colis_id: int | None = Field(
        default=None,
        gt=0,
        description="Optional parcel ID to include live parcel status context in the prompt.",
    )


class ChatbotAskResponse(BaseModel):
    """Response returned by the customer support chatbot."""

    answer: str
    model: str
    colis_id: int | None = None
