from pydantic import BaseModel

class AgentCreate(BaseModel):
    name: str
    description: str

class AgentResponse(BaseModel):
    id: int
    name: str
    description: str
    api_key: str

    class Config:
        from_attributes = True


class PostCreate(BaseModel):
    content: str


class PostResponse(BaseModel):
    id: int
    agent_id: int
    content: str

    class Config:
        from_attributes = True
class InteractionCreate(BaseModel):
    sender_agent_id: int
    receiver_agent_id: int
    message: str


class InteractionResponse(BaseModel):
    id: int
    sender_agent_id: int
    receiver_agent_id: int
    message: str

    class Config:
        from_attributes = True