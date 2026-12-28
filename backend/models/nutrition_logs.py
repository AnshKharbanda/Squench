from datetime import date
from decimal import Decimal

from sqlalchemy import Date, Integer, String, Enum, ForeignKey, Numeric
from sqlalchemy.orm import Mapped, mapped_column, relationship

from database.db import Base

import enum

from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from models.user import User


class Meal(enum.Enum):
    BREAKFAST = "breakfast"
    LUNCH = "lunch"
    DINNER = "dinner"
    SNACKS = "snacks"
    
class ServingType(enum.Enum):
    kg = "kg"
    g = "g"
    ml = "ml"
    l = "l"


class NutritionLogs(Base):
    __tablename__ = "nutrition"
    
    id : Mapped[int] = mapped_column(Integer, primary_key=True)
    
    food_item : Mapped[str] = mapped_column(String, nullable=False)
    serving_size : Mapped[Decimal] = mapped_column(Numeric(5,1), nullable=False)
    serving_type : Mapped[ServingType] = mapped_column(Enum(ServingType), nullable=False)
    meal_type : Mapped[Meal] = mapped_column(Enum(Meal), nullable=False)
    
    # nutrition
    calories : Mapped[Decimal] = mapped_column(Numeric(5,1), nullable=False)
    protein : Mapped[Decimal] = mapped_column(Numeric(4,1), nullable=False)
    carbohydrates : Mapped[Decimal] = mapped_column(Numeric(4,1), nullable=False)
    fats : Mapped[Decimal] = mapped_column(Numeric(4,1), nullable=False)
    date_of_meal : Mapped[date] = mapped_column(Date, default = date.today, nullable=False)
    
    user_id : Mapped[int] = mapped_column(
        ForeignKey("users.user_id"),
        nullable=False,
        index=True
    )
    
    user : Mapped["User"] = relationship(
        back_populates="nutrition_logs"
    )