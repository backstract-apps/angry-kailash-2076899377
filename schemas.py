from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple

import re

class Users(BaseModel):
    email: Optional[str]=None
    password_hash: Optional[str]=None
    first_name: Optional[str]=None
    last_name: Optional[str]=None
    phone_number: Optional[str]=None
    role: Optional[str]=None
    status: Optional[str]=None
    is_verified: Optional[int]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None


class ReadUsers(BaseModel):
    email: Optional[str]=None
    password_hash: Optional[str]=None
    first_name: Optional[str]=None
    last_name: Optional[str]=None
    phone_number: Optional[str]=None
    role: Optional[str]=None
    status: Optional[str]=None
    is_verified: Optional[int]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None
    class Config:
        from_attributes = True


class Vehicles(BaseModel):
    user_id: Optional[int]=None
    license_plate: Optional[str]=None
    make: Optional[str]=None
    model: Optional[str]=None
    color: Optional[str]=None
    is_default: Optional[int]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None


class ReadVehicles(BaseModel):
    user_id: Optional[int]=None
    license_plate: Optional[str]=None
    make: Optional[str]=None
    model: Optional[str]=None
    color: Optional[str]=None
    is_default: Optional[int]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None
    class Config:
        from_attributes = True


class ParkingLots(BaseModel):
    name: Optional[str]=None
    address: Optional[str]=None
    total_slots: Optional[int]=None
    hourly_rate: Optional[float]=None
    is_active: Optional[int]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None


class ReadParkingLots(BaseModel):
    name: Optional[str]=None
    address: Optional[str]=None
    total_slots: Optional[int]=None
    hourly_rate: Optional[float]=None
    is_active: Optional[int]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None
    class Config:
        from_attributes = True


class ParkingSlots(BaseModel):
    lot_id: Optional[int]=None
    slot_number: Optional[str]=None
    slot_type: Optional[str]=None
    status: Optional[str]=None
    is_reserved: Optional[int]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None


class ReadParkingSlots(BaseModel):
    lot_id: Optional[int]=None
    slot_number: Optional[str]=None
    slot_type: Optional[str]=None
    status: Optional[str]=None
    is_reserved: Optional[int]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None
    class Config:
        from_attributes = True


class ParkingSessions(BaseModel):
    vehicle_id: Optional[int]=None
    slot_id: Optional[int]=None
    user_id: Optional[int]=None
    check_in_time: Optional[Any]=None
    check_out_time: Optional[Any]=None
    status: Optional[str]=None
    calculated_duration_minutes: Optional[int]=None
    base_cost: Optional[float]=None
    final_cost: Optional[float]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None


class ReadParkingSessions(BaseModel):
    vehicle_id: Optional[int]=None
    slot_id: Optional[int]=None
    user_id: Optional[int]=None
    check_in_time: Optional[Any]=None
    check_out_time: Optional[Any]=None
    status: Optional[str]=None
    calculated_duration_minutes: Optional[int]=None
    base_cost: Optional[float]=None
    final_cost: Optional[float]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None
    class Config:
        from_attributes = True


class Coupons(BaseModel):
    code: Optional[str]=None
    discount_type: Optional[str]=None
    discount_value: Optional[float]=None
    max_uses: Optional[int]=None
    uses_count: Optional[int]=None
    valid_from: Optional[datetime.date]=None
    valid_until: Optional[datetime.date]=None
    is_active: Optional[int]=None
    created_at: Optional[Any]=None


class ReadCoupons(BaseModel):
    code: Optional[str]=None
    discount_type: Optional[str]=None
    discount_value: Optional[float]=None
    max_uses: Optional[int]=None
    uses_count: Optional[int]=None
    valid_from: Optional[datetime.date]=None
    valid_until: Optional[datetime.date]=None
    is_active: Optional[int]=None
    created_at: Optional[Any]=None
    class Config:
        from_attributes = True


class Payments(BaseModel):
    session_id: Optional[int]=None
    user_id: Optional[int]=None
    coupon_id: Optional[int]=None
    amount_paid: Optional[float]=None
    payment_method: Optional[str]=None
    transaction_id: Optional[str]=None
    status: Optional[str]=None
    payment_date: Optional[Any]=None
    created_at: Optional[Any]=None


class ReadPayments(BaseModel):
    session_id: Optional[int]=None
    user_id: Optional[int]=None
    coupon_id: Optional[int]=None
    amount_paid: Optional[float]=None
    payment_method: Optional[str]=None
    transaction_id: Optional[str]=None
    status: Optional[str]=None
    payment_date: Optional[Any]=None
    created_at: Optional[Any]=None
    class Config:
        from_attributes = True




class PostPayments(BaseModel):
    session_id: Optional[int]=None
    user_id: Optional[int]=None
    coupon_id: Optional[int]=None
    amount_paid: Optional[Any]=None
    payment_method: Optional[str]=None
    transaction_id: Optional[str]=None
    status: Optional[str]=None
    payment_date: Optional[str]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostCoupons(BaseModel):
    code: Optional[str]=None
    discount_type: Optional[str]=None
    discount_value: Optional[Any]=None
    max_uses: Optional[int]=None
    uses_count: Optional[int]=None
    valid_from: Optional[Any]=None
    valid_until: Optional[Any]=None
    is_active: Optional[int]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutCouponsId(BaseModel):
    id: Optional[int]=None
    code: Optional[str]=None
    discount_type: Optional[str]=None
    discount_value: Optional[Any]=None
    max_uses: Optional[int]=None
    uses_count: Optional[int]=None
    valid_from: Optional[Any]=None
    valid_until: Optional[Any]=None
    is_active: Optional[int]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostVehicles(BaseModel):
    user_id: Optional[int]=None
    license_plate: Optional[str]=None
    make: Optional[str]=None
    model: Optional[str]=None
    color: Optional[str]=None
    is_default: Optional[int]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutVehiclesId(BaseModel):
    id: Optional[int]=None
    user_id: Optional[int]=None
    license_plate: Optional[str]=None
    make: Optional[str]=None
    model: Optional[str]=None
    color: Optional[str]=None
    is_default: Optional[int]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutPaymentsId(BaseModel):
    id: Optional[int]=None
    session_id: Optional[int]=None
    user_id: Optional[int]=None
    coupon_id: Optional[int]=None
    amount_paid: Optional[Any]=None
    payment_method: Optional[str]=None
    transaction_id: Optional[str]=None
    status: Optional[str]=None
    payment_date: Optional[str]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: Optional[int]=None
    email: Optional[str]=None
    password_hash: Optional[str]=None
    first_name: Optional[str]=None
    last_name: Optional[str]=None
    phone_number: Optional[str]=None
    role: Optional[str]=None
    status: Optional[str]=None
    is_verified: Optional[int]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostParkingSessions(BaseModel):
    vehicle_id: Optional[int]=None
    slot_id: Optional[int]=None
    user_id: Optional[int]=None
    check_in_time: Optional[str]=None
    check_out_time: Optional[str]=None
    status: Optional[str]=None
    calculated_duration_minutes: Optional[int]=None
    base_cost: Optional[Any]=None
    final_cost: Optional[Any]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostParkingSlots(BaseModel):
    lot_id: Optional[int]=None
    slot_number: Optional[str]=None
    slot_type: Optional[str]=None
    status: Optional[str]=None
    is_reserved: Optional[int]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutParkingSlotsId(BaseModel):
    id: Optional[int]=None
    lot_id: Optional[int]=None
    slot_number: Optional[str]=None
    slot_type: Optional[str]=None
    status: Optional[str]=None
    is_reserved: Optional[int]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostParkingLots(BaseModel):
    name: Optional[str]=None
    address: Optional[str]=None
    total_slots: Optional[int]=None
    hourly_rate: Optional[Any]=None
    is_active: Optional[int]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutParkingLotsId(BaseModel):
    id: Optional[int]=None
    name: Optional[str]=None
    address: Optional[str]=None
    total_slots: Optional[int]=None
    hourly_rate: Optional[Any]=None
    is_active: Optional[int]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutParkingSessionsId(BaseModel):
    id: Optional[int]=None
    vehicle_id: Optional[int]=None
    slot_id: Optional[int]=None
    user_id: Optional[int]=None
    check_in_time: Optional[str]=None
    check_out_time: Optional[str]=None
    status: Optional[str]=None
    calculated_duration_minutes: Optional[int]=None
    base_cost: Optional[Any]=None
    final_cost: Optional[Any]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostUsers(BaseModel):
    email: Optional[str]=None

    @field_validator('email')
    def validate_email(cls, value: Optional[str]):
        if value is None:
            if True:
                return value
            else:
                raise ValueError("Field 'email' cannot be None")
        # Ensure re is imported in the generated file
        pattern = r'''^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'''
        if isinstance(value, str) and not re.match(pattern, value):
            # Use repr() for the regex pattern in the error for clarity
            raise ValueError(f"Field 'email' does not match regex pattern")
        return value
    password_hash: Optional[str]=None

    @field_validator('password_hash')
    def validate_password_hash(cls, value: Optional[str]):
        if value is None:
            if True:
                return value
            else:
                raise ValueError("Field 'password_hash' cannot be None")
        # Ensure re is imported in the generated file
        pattern = r'''^[a-zA-Z0-9!@#$%^&*()_+\-=\[\]{}|;:,.<>?]{8,64}$'''
        if isinstance(value, str) and not re.match(pattern, value):
            # Use repr() for the regex pattern in the error for clarity
            raise ValueError(f"Field 'password_hash' does not match regex pattern")
        return value
    first_name: Optional[str]=None
    last_name: Optional[str]=None
    phone_number: Optional[str]=None
    role: Optional[str]=None
    status: Optional[str]=None
    is_verified: Optional[int]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None

    class Config:
        from_attributes = True

