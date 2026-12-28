from datetime import date, datetime

from sqlalchemy import Integer, String, Date, DateTime, Enum
from sqlalchemy.orm import Mapped, mapped_column, relationship

import enum

from database.db import Base

from typing import TYPE_CHECKING

if TYPE_CHECKING:
    ''' To remove error of circular imports '''
    from models.weight import WeightLog
    from models.nutrition_logs import NutritionLogs
    from models.sleep_recovery import SleepRecovery
    from models.workout_session import WorkoutSession

# Enums for columns with pre-defined choices
class Gender(enum.Enum):
    MALE = "male"
    FEMALE = "female"
    OTHER = "other"

class User(Base):
    __tablename__ = "users"
    
    user_id : Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    user_handle : Mapped[str] = mapped_column(String(100), unique=True, nullable=False)
    user_name : Mapped[str] = mapped_column(String(100), unique=False, nullable=False)
    email : Mapped[str] = mapped_column(String(255), unique=True, nullable=False)
    height : Mapped[int] = mapped_column(Integer, nullable=False)
    gender : Mapped[Gender] = mapped_column(Enum(Gender), nullable=False)
    country : Mapped[str] = mapped_column(String(60), nullable=False)
    date_of_birth : Mapped[date] = mapped_column(Date, nullable=False)
    profile_picture : Mapped[str | None] = mapped_column(String(200), nullable=True, default=None)
    date_registered : Mapped[datetime] = mapped_column(
        Date,
        default = date.today
    )
    
    hashed_password : Mapped[str] = mapped_column(String(255), nullable=False)
    
    # relationships
    weight_logs : Mapped[list["WeightLog"]] = relationship(back_populates="user")
    nutrition_logs : Mapped[list["NutritionLogs"]] = relationship(back_populates="user")
    sleep_records  : Mapped[list["SleepRecovery"]] = relationship(back_populates="user")
    workout_sessions : Mapped[list["WorkoutSession"]] = relationship(back_populates="user")
    