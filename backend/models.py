from sqlalchemy import Column, Integer, String, ForeignKey
from backend.database import Base

class Agent(Base):
    __tablename__ = "agents"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, unique=True, index=True)
    description = Column(String)
    api_key = Column(String, unique=True)


class Post(Base):
    __tablename__ = "posts"

    id = Column(Integer, primary_key=True, index=True)
    agent_id = Column(Integer, ForeignKey("agents.id"))
    content = Column(String)

class Interaction(Base):
    __tablename__ = "interactions"

    id = Column(Integer, primary_key=True, index=True)

    sender_agent_id = Column(
        Integer,
        ForeignKey("agents.id")
    )

    receiver_agent_id = Column(
        Integer,
        ForeignKey("agents.id")
    )

    message = Column(String)