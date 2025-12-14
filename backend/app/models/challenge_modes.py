"""Режимы испытаний."""
import uuid

from sqlmodel import Field, SQLModel


class ChallengeModeBase(SQLModel):
    title: str = Field()


class ChallengeModePublic(ChallengeModeBase):
    id: uuid.UUID

class ChallengeModes(SQLModel):
    data: list[ChallengeModePublic]
    count: int


class ChallengeModeCreate(ChallengeModeBase):
    pass


class ChallengeMode(ChallengeModeBase, table=True):
    id: uuid.UUID = Field(default_factory=uuid.uuid4, primary_key=True)
