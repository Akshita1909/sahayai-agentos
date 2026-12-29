from fastapi import FastAPI
from pydantic import BaseModel, Field
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.db import Scheme, engine
from app.eligibility import check_all

app = FastAPI(title="SahayAI AgentOS")


class Person(BaseModel):
    age: int = Field(ge=0, le=120)
    has_account: bool
    is_taxpayer: bool  # true if they pay income tax now or ever did


def load_schemes():
    with Session(engine) as session:
        rows = session.scalars(select(Scheme).order_by(Scheme.id))
        return [
            {column.name: getattr(row, column.name) for column in Scheme.__table__.columns}
            for row in rows
        ]


@app.get("/health")
def health():
    return {"status": "ok"}


@app.post("/check")
def check(person: Person):
    results = check_all(person.age, person.has_account, person.is_taxpayer, load_schemes())
    return {"results": results}
