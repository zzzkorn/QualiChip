"""Режимы испытаний."""
import uuid

from fastapi import APIRouter
from sqlmodel import func, select

from app.api.deps import SessionDep
from app.models.challenge_modes import (
    ChallengeMode,
    ChallengeModeCreate,
    ChallengeModes,
)

router = APIRouter(prefix="/challenge_modes", tags=["challenge_modes"])

@router.get(
    "/",
    response_model=ChallengeModes,
)
def read_page(
    session: SessionDep,
    skip: int = 0,
    limit: int = 100,
) -> ChallengeModes:
    """
    Read page.
    """
    count_statement = select(func.count()).select_from(ChallengeMode)
    count = session.exec(count_statement).one()

    statement = select(ChallengeMode).offset(skip).limit(limit)
    modes = session.exec(statement).all()

    return ChallengeModes(data=modes, count=count)


@router.get("/{mode_id}", response_model=ChallengeMode)
def read(mode_id: uuid.UUID, session: SessionDep) -> ChallengeMode| None:
    """
    Get a specific user by id.
    """
    return session.get(ChallengeMode, mode_id)


@router.post("/", response_model=ChallengeMode)
def create(values: ChallengeModeCreate, session: SessionDep) -> ChallengeMode:
    """
    Create.
    """

    mode = ChallengeMode(
        title=values.title,
    )

    session.add(mode)
    session.commit()

    return mode
