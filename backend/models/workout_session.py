from datetime import date

from sqlalchemy import Date, Integer, String, ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship

from database.db import Base

from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from models.user import User
    from models.sessionexercise import SessionExercise


class WorkoutSession(Base):
    __tablename__ = "workout_session"
    
    workout_session_id : Mapped[int] = mapped_column(Integer, primary_key=True)
    
    workout_name : Mapped[str] = mapped_column(String, nullable=False)
    date_recorded : Mapped[date] = mapped_column(
        Date,
        default = date.today,
        nullable=False,
        index=True
    )
    
    remarks : Mapped[str | None] = mapped_column(String(100))
    
    user_id : Mapped[int] = mapped_column(
        ForeignKey("users.user_id"),
        nullable=False
    )
    
    user : Mapped["User"] = relationship(
        back_populates="workout_sessions"
    )
    
    exercises : Mapped[list["SessionExercise"]] = relationship(
        back_populates="workout_session"
    )