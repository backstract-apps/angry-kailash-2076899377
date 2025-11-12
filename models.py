from sqlalchemy.ext.declarative import as_declarative, declared_attr
from sqlalchemy.orm import class_mapper
import uuid
from datetime import datetime
from decimal import Decimal

from sqlalchemy import Column, Integer, String, Boolean, DateTime, Time, Float, Text, ForeignKey, JSON, Numeric, Date, \
    TIMESTAMP, UUID, LargeBinary, text, Interval
from sqlalchemy.types import Enum
from sqlalchemy.ext.declarative import declarative_base


@as_declarative()
class Base:
    id: int
    __name__: str

    # Auto-generate table name if not provided
    @declared_attr
    def __tablename__(cls):
        return cls.__name__.lower()

    # Generic to_dict() method
    def to_dict(self):
        """
        Converts the SQLAlchemy model instance to a dictionary, ensuring UUID fields are converted to strings.
        """
        result = {}
        for column in class_mapper(self.__class__).columns:
            value = getattr(self, column.key)
                # Handle UUID fields
            if isinstance(value, uuid.UUID):
                value = str(value)
            # Handle datetime fields
            elif isinstance(value, datetime):
                value = value.isoformat()  # Convert to ISO 8601 string
            # Handle Decimal fields
            elif isinstance(value, Decimal):
                value = float(value)

            result[column.key] = value
        return result




class Users(Base):
    __tablename__ = 'users'
    id = Column(Integer, primary_key=True, autoincrement=True )
    email = Column(String, primary_key=False )
    password_hash = Column(String, primary_key=False )
    first_name = Column(String, primary_key=False )
    last_name = Column(String, primary_key=False )
    phone_number = Column(String, primary_key=False )
    role = Column(String, primary_key=False )
    status = Column(String, primary_key=False )
    is_verified = Column(Integer, primary_key=False )
    created_at = Column(DateTime, primary_key=False )
    updated_at = Column(DateTime, primary_key=False )


class Vehicles(Base):
    __tablename__ = 'vehicles'
    id = Column(Integer, primary_key=True, autoincrement=True )
    user_id = Column(Integer, primary_key=False )
    license_plate = Column(String, primary_key=False )
    make = Column(String, primary_key=False )
    model = Column(String, primary_key=False )
    color = Column(String, primary_key=False )
    is_default = Column(Integer, primary_key=False )
    created_at = Column(DateTime, primary_key=False )
    updated_at = Column(DateTime, primary_key=False )


class ParkingLots(Base):
    __tablename__ = 'parking_lots'
    id = Column(Integer, primary_key=True, autoincrement=True )
    name = Column(String, primary_key=False )
    address = Column(String, primary_key=False )
    total_slots = Column(Integer, primary_key=False )
    hourly_rate = Column(Float, primary_key=False )
    is_active = Column(Integer, primary_key=False )
    created_at = Column(DateTime, primary_key=False )
    updated_at = Column(DateTime, primary_key=False )


class ParkingSlots(Base):
    __tablename__ = 'parking_slots'
    id = Column(Integer, primary_key=True, autoincrement=True )
    lot_id = Column(Integer, primary_key=False )
    slot_number = Column(String, primary_key=False )
    slot_type = Column(String, primary_key=False )
    status = Column(String, primary_key=False )
    is_reserved = Column(Integer, primary_key=False )
    created_at = Column(DateTime, primary_key=False )
    updated_at = Column(DateTime, primary_key=False )


class ParkingSessions(Base):
    __tablename__ = 'parking_sessions'
    id = Column(Integer, primary_key=True, autoincrement=True )
    vehicle_id = Column(Integer, primary_key=False )
    slot_id = Column(Integer, primary_key=False )
    user_id = Column(Integer, primary_key=False )
    check_in_time = Column(DateTime, primary_key=False )
    check_out_time = Column(DateTime, primary_key=False )
    status = Column(String, primary_key=False )
    calculated_duration_minutes = Column(Integer, primary_key=False )
    base_cost = Column(Float, primary_key=False )
    final_cost = Column(Float, primary_key=False )
    created_at = Column(DateTime, primary_key=False )
    updated_at = Column(DateTime, primary_key=False )


class Coupons(Base):
    __tablename__ = 'coupons'
    id = Column(Integer, primary_key=True, autoincrement=True )
    code = Column(String, primary_key=False )
    discount_type = Column(String, primary_key=False )
    discount_value = Column(Float, primary_key=False )
    max_uses = Column(Integer, primary_key=False )
    uses_count = Column(Integer, primary_key=False )
    valid_from = Column(Date, primary_key=False )
    valid_until = Column(Date, primary_key=False )
    is_active = Column(Integer, primary_key=False )
    created_at = Column(DateTime, primary_key=False )


class Payments(Base):
    __tablename__ = 'payments'
    id = Column(Integer, primary_key=True, autoincrement=True )
    session_id = Column(Integer, primary_key=False )
    user_id = Column(Integer, primary_key=False )
    coupon_id = Column(Integer, primary_key=False )
    amount_paid = Column(Float, primary_key=False )
    payment_method = Column(String, primary_key=False )
    transaction_id = Column(String, primary_key=False )
    status = Column(String, primary_key=False )
    payment_date = Column(DateTime, primary_key=False )
    created_at = Column(DateTime, primary_key=False )


