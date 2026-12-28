from fastapi import FastAPI
from pydantic import BaseModel, Field

from app.eligibility import check_all

app = FastAPI(title="SahayAI AgentOS")


class Person(BaseModel):
    age: int = Field(ge=0, le=120)
    has_account: bool
    is_taxpayer: bool  # true if they pay income tax now or ever did


@app.get("/health")
def health():
    return {"status": "ok"}


@app.post("/check")
def check(person: Person):
    return {"results": check_all(person.age, person.has_account, person.is_taxpayer)}
