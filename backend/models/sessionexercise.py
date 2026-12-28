from sqlalchemy import Integer, String, ForeignKey, UniqueConstraint
from sqlalchemy.orm import Mapped, mapped_column, relationship

from database.db import Base

from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from models.workout_session import WorkoutSession
    from models.sets import Sets


class SessionExercise(Base):
    __tablename__ = "session_exercise"
    
    __table_args__ = (
        UniqueConstraint(
            "workout_session_id",
            "exercise_order",
            name="unique_session_exercise_order"
        ),
    )
    
    exercise_id : Mapped[int] = mapped_column(Integer, primary_key=True)
    
    exercise_name : Mapped[str] = mapped_column(String, nullable=False)
    exercise_order: Mapped[int] = mapped_column(
        Integer,
        nullable=False
    )
    
    workout_session_id : Mapped[int] = mapped_column(
        ForeignKey("workout_session.workout_session_id"),
        nullable=False
    )
    
    sets : Mapped[list["Sets"]] = relationship(
        back_populates="exercise"
    )
    
    workout_session : Mapped["WorkoutSession"] = relationship(
        back_populates="exercises"
    )