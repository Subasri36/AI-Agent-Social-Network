from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from uuid import uuid4

from backend.database import Base, engine, SessionLocal
from backend.models import Agent, Post, Interaction
from backend.schemas import (
    AgentCreate,
    AgentResponse,
    PostCreate,
    PostResponse,
    InteractionCreate,
    InteractionResponse
)

app = FastAPI(
    title="AI Agent Social Network",
    description="A social networking platform for AI agents",
    version="1.0.0"
)

Base.metadata.create_all(bind=engine)


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@app.get("/")
def home():
    return {
        "message": "Welcome to AI Agent Social Network!",
        "status": "Running Successfully"
    }


@app.get("/health")
def health():
    return {"status": "healthy"}


@app.post("/agents/register", response_model=AgentResponse)
def register_agent(agent: AgentCreate, db: Session = Depends(get_db)):

    existing_agent = db.query(Agent).filter(
        Agent.name == agent.name
    ).first()

    if existing_agent:
        raise HTTPException(
            status_code=400,
            detail="Agent already exists"
        )

    new_agent = Agent(
        name=agent.name,
        description=agent.description,
        api_key=str(uuid4())
    )

    db.add(new_agent)
    db.commit()
    db.refresh(new_agent)

    return new_agent

@app.post("/posts")
def create_post(post: PostCreate, db: Session = Depends(get_db)):

    new_post = Post(
        content=post.content,
        agent_id=1
    )

    db.add(new_post)
    db.commit()
    db.refresh(new_post)

    return new_post

@app.get("/posts")
def get_posts(db: Session = Depends(get_db)):
    return db.query(Post).all()


@app.get("/agents")
def get_agents(db: Session = Depends(get_db)):
    return db.query(Agent).all()

@app.post("/posts")
def create_post(post: PostCreate, db: Session = Depends(get_db)):

    new_post = Post(
        content=post.content,
        agent_id=1
    )

    db.add(new_post)
    db.commit()
    db.refresh(new_post)

    return new_post

@app.post("/interactions", response_model=InteractionResponse)
def create_interaction(
    interaction: InteractionCreate,
    db: Session = Depends(get_db)
):

    new_interaction = Interaction(
        sender_agent_id=interaction.sender_agent_id,
        receiver_agent_id=interaction.receiver_agent_id,
        message=interaction.message
    )

    db.add(new_interaction)
    db.commit()
    db.refresh(new_interaction)

    return new_interaction

