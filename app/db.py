import os

from dotenv import load_dotenv
from sqlalchemy import JSON, create_engine, select
from sqlalchemy.orm import DeclarativeBase, Mapped, Session, mapped_column

from app.schemes import SCHEMES

load_dotenv()
password = os.environ["POSTGRES_PASSWORD"]
engine = create_engine(f"postgresql+psycopg://sahayai:{password}@127.0.0.1:5433/sahayai")


class Base(DeclarativeBase):
    pass


class Scheme(Base):
    __tablename__ = "schemes"

    id: Mapped[str] = mapped_column(primary_key=True)
    name: Mapped[str]
    type: Mapped[str]
    min_age: Mapped[int]
    max_age: Mapped[int]
    needs_account: Mapped[bool]
    excludes_taxpayers: Mapped[bool]
    cost: Mapped[str]
    sources: Mapped[list[str]] = mapped_column(JSON)


def seed():
    Base.metadata.create_all(engine)
    with Session(engine) as session:
        for data in SCHEMES:
            session.merge(Scheme(**data))  # insert, or update if the id exists
        session.commit()
        print([s.id for s in session.scalars(select(Scheme).order_by(Scheme.id))])


if __name__ == "__main__":
    seed()
