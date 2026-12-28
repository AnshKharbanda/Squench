from datetime import date
from decimal import Decimal

from sqlalchemy import Date, ForeignKey, Integer, Numeric
from sqlalchemy.orm import Mapped, mapped_column, relationship

from database.db import Base

from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from models.user import User


class WeightLog(Base):
    __tablename__ = "weight_log"
    
    id : Mapped[int] = mapped_column(Integer, primary_key=True)
    
    user_id : Mapped[int] = mapped_column(
        ForeignKey("users.user_id"),
        nullable=False,
        index=True
    )
    
    weight_recorded : Mapped[Decimal] = mapped_column(Numeric(4,1), nullable=False)
    date_uploaded : Mapped[date] = mapped_column(Date, default=date.today, nullable=False)
    
    
    user : Mapped["User"] = relationship(back_populates="weight_logs")