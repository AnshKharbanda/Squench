from datetime import date
from decimal import Decimal

from sqlalchemy import Date, Integer, String, ForeignKey, Numeric, JSON, UniqueConstraint
from sqlalchemy.orm import Mapped, mapped_column, relationship

from database.db import Base

from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from models.user import User



class SleepRecovery(Base):
    __tablename__ = "sleep_recovery"
    
    __table_args__ = (
        UniqueConstraint(
            "user_id",
            "date_recorded",
            name="unique_user_recovery_date"
        ),
    )
    
    id : Mapped[int] = mapped_column(Integer, primary_key=True)
    
    sleep_duration : Mapped[Decimal] = mapped_column(Numeric(3,1), nullable=False)
    date_recorded : Mapped[Date] = mapped_column(
        Date,
        default=date.today,
        nullable=False
    )
    
    check_ins : Mapped[str | None] = mapped_column(String(250))
    muscle_soreness : Mapped[dict | None] = mapped_column(JSON)
    
    user_id : Mapped[int] = mapped_column(
        ForeignKey("users.user_id"),
        nullable = False
    )
    
    user : Mapped["User"] = relationship(
        back_populates="sleep_records"
    )
    