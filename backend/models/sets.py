from decimal import Decimal

from sqlalchemy import Integer, String, ForeignKey, Numeric, UniqueConstraint
from sqlalchemy.orm import Mapped, mapped_column, relationship

from database.db import Base

from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from models.sessionexercise import SessionExercise


class Sets(Base):
    __tablename__ = "sets"
    
    __table_args__ = (
        UniqueConstraint(
            "exercise_id",
            "set_number",
            name="unique_exercise_set_number"
        ),
    )
    
    set_id : Mapped[int] = mapped_column(Integer, primary_key=True)
    
    set_number : Mapped[int] = mapped_column(Integer, nullable=False)
    reps : Mapped[int] = mapped_column(Integer, nullable=False)
    rpe : Mapped[Decimal | None] = mapped_column(Numeric(3,1))
    weight_used : Mapped[Decimal] = mapped_column(Numeric(4,1), nullable=False)
    remarks : Mapped[str | None] = mapped_column(String(100))
    
    
    
    
    exercise_id : Mapped[int] = mapped_column(
        ForeignKey("session_exercise.exercise_id"),
        nullable=False
    )
    
    exercise : Mapped["SessionExercise"] = relationship(
        back_populates="sets"
    )