from sqlalchemy.orm import Session, aliased
from database import SessionLocal
from sqlalchemy import and_, or_
from typing import *
from fastapi import Request, UploadFile, HTTPException
import models, schemas
import boto3
import jwt
from datetime import datetime
import requests
import math
import random
import asyncio
from pathlib import Path


def convert_to_datetime(date_string):
    if date_string is None:
        return None
    from fastapi import HTTPException

    if "T" in date_string:
        try:
            return datetime.fromisoformat(date_string.replace("Z", "+00:00"))
        except ValueError:
            date_part = date_string.split("T")[0]
            try:
                return datetime.strptime(date_part, "%Y-%m-%d")
            except ValueError:
                raise HTTPException(
                    status_code=422,
                    detail=f"Improper format in datetime: {date_string}",
                )
    else:
        try:
            return datetime.strptime(date_string, "%Y-%m-%d")
        except ValueError:
            raise HTTPException(
                status_code=422, detail=f"Improper format in datetime: {date_string}"
            )


async def get_users(db: Session):

    query = db.query(models.Users)

    users_all = query.all()
    users_all = (
        [new_data.to_dict() for new_data in users_all] if users_all else users_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_all": users_all},
    }
    return res


async def get_payments(db: Session):

    query = db.query(models.Payments)

    payments_all = query.all()
    payments_all = (
        [new_data.to_dict() for new_data in payments_all]
        if payments_all
        else payments_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"payments_all": payments_all},
    }
    return res


async def get_payments_id(db: Session, id: int):

    query = db.query(models.Payments)
    query = query.filter(and_(models.Payments.id == id))

    payments_one = query.first()

    payments_one = (
        (
            payments_one.to_dict()
            if hasattr(payments_one, "to_dict")
            else vars(payments_one)
        )
        if payments_one
        else payments_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"payments_one": payments_one},
    }
    return res


async def post_payments(db: Session, raw_data: schemas.PostPayments):
    session_id: int = raw_data.session_id
    user_id: int = raw_data.user_id
    coupon_id: int = raw_data.coupon_id
    amount_paid: float = raw_data.amount_paid
    payment_method: str = raw_data.payment_method
    transaction_id: str = raw_data.transaction_id
    status: str = raw_data.status
    payment_date: str = convert_to_datetime(raw_data.payment_date)
    created_at: str = convert_to_datetime(raw_data.created_at)

    record_to_be_added = {
        "status": status,
        "user_id": user_id,
        "coupon_id": coupon_id,
        "created_at": created_at,
        "session_id": session_id,
        "amount_paid": amount_paid,
        "payment_date": payment_date,
        "payment_method": payment_method,
        "transaction_id": transaction_id,
    }
    new_payments = models.Payments(**record_to_be_added)
    db.add(new_payments)
    db.commit()
    db.refresh(new_payments)
    payments_inserted_record = new_payments.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"payments_inserted_record": payments_inserted_record},
    }
    return res


async def get_parking_sessions(db: Session):

    query = db.query(models.ParkingSessions)

    parking_sessions_all = query.all()
    parking_sessions_all = (
        [new_data.to_dict() for new_data in parking_sessions_all]
        if parking_sessions_all
        else parking_sessions_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"parking_sessions_all": parking_sessions_all},
    }
    return res


async def get_parking_sessions_id(db: Session, id: int):

    query = db.query(models.ParkingSessions)
    query = query.filter(and_(models.ParkingSessions.id == id))

    parking_sessions_one = query.first()

    parking_sessions_one = (
        (
            parking_sessions_one.to_dict()
            if hasattr(parking_sessions_one, "to_dict")
            else vars(parking_sessions_one)
        )
        if parking_sessions_one
        else parking_sessions_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"parking_sessions_one": parking_sessions_one},
    }
    return res


async def get_coupons_id(db: Session, id: int):

    query = db.query(models.Coupons)
    query = query.filter(and_(models.Coupons.id == id))

    coupons_one = query.first()

    coupons_one = (
        (
            coupons_one.to_dict()
            if hasattr(coupons_one, "to_dict")
            else vars(coupons_one)
        )
        if coupons_one
        else coupons_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"coupons_one": coupons_one},
    }
    return res


async def post_coupons(db: Session, raw_data: schemas.PostCoupons):
    code: str = raw_data.code
    discount_type: str = raw_data.discount_type
    discount_value: float = raw_data.discount_value
    max_uses: int = raw_data.max_uses
    uses_count: int = raw_data.uses_count
    valid_from: datetime.date = raw_data.valid_from
    valid_until: datetime.date = raw_data.valid_until
    is_active: int = raw_data.is_active
    created_at: str = convert_to_datetime(raw_data.created_at)

    record_to_be_added = {
        "code": code,
        "max_uses": max_uses,
        "is_active": is_active,
        "created_at": created_at,
        "uses_count": uses_count,
        "valid_from": valid_from,
        "valid_until": valid_until,
        "discount_type": discount_type,
        "discount_value": discount_value,
    }
    new_coupons = models.Coupons(**record_to_be_added)
    db.add(new_coupons)
    db.commit()
    db.refresh(new_coupons)
    coupons_inserted_record = new_coupons.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"coupons_inserted_record": coupons_inserted_record},
    }
    return res


async def put_coupons_id(db: Session, raw_data: schemas.PutCouponsId):
    id: int = raw_data.id
    code: str = raw_data.code
    discount_type: str = raw_data.discount_type
    discount_value: float = raw_data.discount_value
    max_uses: int = raw_data.max_uses
    uses_count: int = raw_data.uses_count
    valid_from: datetime.date = raw_data.valid_from
    valid_until: datetime.date = raw_data.valid_until
    is_active: int = raw_data.is_active
    created_at: str = convert_to_datetime(raw_data.created_at)

    query = db.query(models.Coupons)
    query = query.filter(and_(models.Coupons.id == id))
    coupons_edited_record = query.first()

    if coupons_edited_record:
        for key, value in {
            "id": id,
            "code": code,
            "max_uses": max_uses,
            "is_active": is_active,
            "created_at": created_at,
            "uses_count": uses_count,
            "valid_from": valid_from,
            "valid_until": valid_until,
            "discount_type": discount_type,
            "discount_value": discount_value,
        }.items():
            setattr(coupons_edited_record, key, value)

        db.commit()
        db.refresh(coupons_edited_record)

        coupons_edited_record = (
            coupons_edited_record.to_dict()
            if hasattr(coupons_edited_record, "to_dict")
            else vars(coupons_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"coupons_edited_record": coupons_edited_record},
    }
    return res


async def get_parking_slots_id(db: Session, id: int):

    query = db.query(models.ParkingSlots)
    query = query.filter(and_(models.ParkingSlots.id == id))

    parking_slots_one = query.first()

    parking_slots_one = (
        (
            parking_slots_one.to_dict()
            if hasattr(parking_slots_one, "to_dict")
            else vars(parking_slots_one)
        )
        if parking_slots_one
        else parking_slots_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"parking_slots_one": parking_slots_one},
    }
    return res


async def get_vehicles_id(db: Session, id: int):

    query = db.query(models.Vehicles)
    query = query.filter(and_(models.Vehicles.id == id))

    vehicles_one = query.first()

    vehicles_one = (
        (
            vehicles_one.to_dict()
            if hasattr(vehicles_one, "to_dict")
            else vars(vehicles_one)
        )
        if vehicles_one
        else vehicles_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"vehicles_one": vehicles_one},
    }
    return res


async def post_vehicles(db: Session, raw_data: schemas.PostVehicles):
    user_id: int = raw_data.user_id
    license_plate: str = raw_data.license_plate
    make: str = raw_data.make
    model: str = raw_data.model
    color: str = raw_data.color
    is_default: int = raw_data.is_default
    created_at: str = convert_to_datetime(raw_data.created_at)
    updated_at: str = convert_to_datetime(raw_data.updated_at)

    record_to_be_added = {
        "make": make,
        "color": color,
        "model": model,
        "user_id": user_id,
        "created_at": created_at,
        "is_default": is_default,
        "updated_at": updated_at,
        "license_plate": license_plate,
    }
    new_vehicles = models.Vehicles(**record_to_be_added)
    db.add(new_vehicles)
    db.commit()
    db.refresh(new_vehicles)
    vehicles_inserted_record = new_vehicles.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"vehicles_inserted_record": vehicles_inserted_record},
    }
    return res


async def put_vehicles_id(db: Session, raw_data: schemas.PutVehiclesId):
    id: int = raw_data.id
    user_id: int = raw_data.user_id
    license_plate: str = raw_data.license_plate
    make: str = raw_data.make
    model: str = raw_data.model
    color: str = raw_data.color
    is_default: int = raw_data.is_default
    created_at: str = convert_to_datetime(raw_data.created_at)
    updated_at: str = convert_to_datetime(raw_data.updated_at)

    query = db.query(models.Vehicles)
    query = query.filter(and_(models.Vehicles.id == id))
    vehicles_edited_record = query.first()

    if vehicles_edited_record:
        for key, value in {
            "id": id,
            "make": make,
            "color": color,
            "model": model,
            "user_id": user_id,
            "created_at": created_at,
            "is_default": is_default,
            "updated_at": updated_at,
            "license_plate": license_plate,
        }.items():
            setattr(vehicles_edited_record, key, value)

        db.commit()
        db.refresh(vehicles_edited_record)

        vehicles_edited_record = (
            vehicles_edited_record.to_dict()
            if hasattr(vehicles_edited_record, "to_dict")
            else vars(vehicles_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"vehicles_edited_record": vehicles_edited_record},
    }
    return res


async def put_payments_id(db: Session, raw_data: schemas.PutPaymentsId):
    id: int = raw_data.id
    session_id: int = raw_data.session_id
    user_id: int = raw_data.user_id
    coupon_id: int = raw_data.coupon_id
    amount_paid: float = raw_data.amount_paid
    payment_method: str = raw_data.payment_method
    transaction_id: str = raw_data.transaction_id
    status: str = raw_data.status
    payment_date: str = convert_to_datetime(raw_data.payment_date)
    created_at: str = convert_to_datetime(raw_data.created_at)

    query = db.query(models.Payments)
    query = query.filter(and_(models.Payments.id == id))
    payments_edited_record = query.first()

    if payments_edited_record:
        for key, value in {
            "id": id,
            "status": status,
            "user_id": user_id,
            "coupon_id": coupon_id,
            "created_at": created_at,
            "session_id": session_id,
            "amount_paid": amount_paid,
            "payment_date": payment_date,
            "payment_method": payment_method,
            "transaction_id": transaction_id,
        }.items():
            setattr(payments_edited_record, key, value)

        db.commit()
        db.refresh(payments_edited_record)

        payments_edited_record = (
            payments_edited_record.to_dict()
            if hasattr(payments_edited_record, "to_dict")
            else vars(payments_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"payments_edited_record": payments_edited_record},
    }
    return res


async def delete_payments_id(db: Session, id: int):

    query = db.query(models.Payments)
    query = query.filter(and_(models.Payments.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        payments_deleted = record_to_delete.to_dict()
    else:
        payments_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"payments_deleted": payments_deleted},
    }
    return res


async def get_users_id(db: Session, id: int):

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))

    users_one = query.first()

    users_one = (
        (users_one.to_dict() if hasattr(users_one, "to_dict") else vars(users_one))
        if users_one
        else users_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_one": users_one},
    }
    return res


async def put_users_id(db: Session, raw_data: schemas.PutUsersId):
    id: int = raw_data.id
    email: str = raw_data.email
    password_hash: str = raw_data.password_hash
    first_name: str = raw_data.first_name
    last_name: str = raw_data.last_name
    phone_number: str = raw_data.phone_number
    role: str = raw_data.role
    status: str = raw_data.status
    is_verified: int = raw_data.is_verified
    created_at: str = convert_to_datetime(raw_data.created_at)
    updated_at: str = convert_to_datetime(raw_data.updated_at)

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))
    users_edited_record = query.first()

    if users_edited_record:
        for key, value in {
            "id": id,
            "role": role,
            "email": email,
            "status": status,
            "last_name": last_name,
            "created_at": created_at,
            "first_name": first_name,
            "updated_at": updated_at,
            "is_verified": is_verified,
            "phone_number": phone_number,
            "password_hash": password_hash,
        }.items():
            setattr(users_edited_record, key, value)

        db.commit()
        db.refresh(users_edited_record)

        users_edited_record = (
            users_edited_record.to_dict()
            if hasattr(users_edited_record, "to_dict")
            else vars(users_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_edited_record": users_edited_record},
    }
    return res


async def delete_users_id(db: Session, id: int):

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        users_deleted = record_to_delete.to_dict()
    else:
        users_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_deleted": users_deleted},
    }
    return res


async def post_parking_sessions(db: Session, raw_data: schemas.PostParkingSessions):
    vehicle_id: int = raw_data.vehicle_id
    slot_id: int = raw_data.slot_id
    user_id: int = raw_data.user_id
    check_in_time: str = convert_to_datetime(raw_data.check_in_time)
    check_out_time: str = convert_to_datetime(raw_data.check_out_time)
    status: str = raw_data.status
    calculated_duration_minutes: int = raw_data.calculated_duration_minutes
    base_cost: float = raw_data.base_cost
    final_cost: float = raw_data.final_cost
    created_at: str = convert_to_datetime(raw_data.created_at)
    updated_at: str = convert_to_datetime(raw_data.updated_at)

    record_to_be_added = {
        "status": status,
        "slot_id": slot_id,
        "user_id": user_id,
        "base_cost": base_cost,
        "created_at": created_at,
        "final_cost": final_cost,
        "updated_at": updated_at,
        "vehicle_id": vehicle_id,
        "check_in_time": check_in_time,
        "check_out_time": check_out_time,
        "calculated_duration_minutes": calculated_duration_minutes,
    }
    new_parking_sessions = models.ParkingSessions(**record_to_be_added)
    db.add(new_parking_sessions)
    db.commit()
    db.refresh(new_parking_sessions)
    parking_sessions_inserted_record = new_parking_sessions.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"parking_sessions_inserted_record": parking_sessions_inserted_record},
    }
    return res


async def delete_parking_sessions_id(db: Session, id: int):

    query = db.query(models.ParkingSessions)
    query = query.filter(and_(models.ParkingSessions.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        parking_sessions_deleted = record_to_delete.to_dict()
    else:
        parking_sessions_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"parking_sessions_deleted": parking_sessions_deleted},
    }
    return res


async def get_parking_slots(db: Session):

    query = db.query(models.ParkingSlots)

    parking_slots_all = query.all()
    parking_slots_all = (
        [new_data.to_dict() for new_data in parking_slots_all]
        if parking_slots_all
        else parking_slots_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"parking_slots_all": parking_slots_all},
    }
    return res


async def post_parking_slots(db: Session, raw_data: schemas.PostParkingSlots):
    lot_id: int = raw_data.lot_id
    slot_number: str = raw_data.slot_number
    slot_type: str = raw_data.slot_type
    status: str = raw_data.status
    is_reserved: int = raw_data.is_reserved
    created_at: str = convert_to_datetime(raw_data.created_at)
    updated_at: str = convert_to_datetime(raw_data.updated_at)

    record_to_be_added = {
        "lot_id": lot_id,
        "status": status,
        "slot_type": slot_type,
        "created_at": created_at,
        "updated_at": updated_at,
        "is_reserved": is_reserved,
        "slot_number": slot_number,
    }
    new_parking_slots = models.ParkingSlots(**record_to_be_added)
    db.add(new_parking_slots)
    db.commit()
    db.refresh(new_parking_slots)
    parking_slots_inserted_record = new_parking_slots.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"parking_slots_inserted_record": parking_slots_inserted_record},
    }
    return res


async def put_parking_slots_id(db: Session, raw_data: schemas.PutParkingSlotsId):
    id: int = raw_data.id
    lot_id: int = raw_data.lot_id
    slot_number: str = raw_data.slot_number
    slot_type: str = raw_data.slot_type
    status: str = raw_data.status
    is_reserved: int = raw_data.is_reserved
    created_at: str = convert_to_datetime(raw_data.created_at)
    updated_at: str = convert_to_datetime(raw_data.updated_at)

    query = db.query(models.ParkingSlots)
    query = query.filter(and_(models.ParkingSlots.id == id))
    parking_slots_edited_record = query.first()

    if parking_slots_edited_record:
        for key, value in {
            "id": id,
            "lot_id": lot_id,
            "status": status,
            "slot_type": slot_type,
            "created_at": created_at,
            "updated_at": updated_at,
            "is_reserved": is_reserved,
            "slot_number": slot_number,
        }.items():
            setattr(parking_slots_edited_record, key, value)

        db.commit()
        db.refresh(parking_slots_edited_record)

        parking_slots_edited_record = (
            parking_slots_edited_record.to_dict()
            if hasattr(parking_slots_edited_record, "to_dict")
            else vars(parking_slots_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"parking_slots_edited_record": parking_slots_edited_record},
    }
    return res


async def delete_parking_slots_id(db: Session, id: int):

    query = db.query(models.ParkingSlots)
    query = query.filter(and_(models.ParkingSlots.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        parking_slots_deleted = record_to_delete.to_dict()
    else:
        parking_slots_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"parking_slots_deleted": parking_slots_deleted},
    }
    return res


async def get_parking_lots_id(db: Session, id: int):

    query = db.query(models.ParkingLots)
    query = query.filter(and_(models.ParkingLots.id == id))

    parking_lots_one = query.first()

    parking_lots_one = (
        (
            parking_lots_one.to_dict()
            if hasattr(parking_lots_one, "to_dict")
            else vars(parking_lots_one)
        )
        if parking_lots_one
        else parking_lots_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"parking_lots_one": parking_lots_one},
    }
    return res


async def post_parking_lots(db: Session, raw_data: schemas.PostParkingLots):
    name: str = raw_data.name
    address: str = raw_data.address
    total_slots: int = raw_data.total_slots
    hourly_rate: float = raw_data.hourly_rate
    is_active: int = raw_data.is_active
    created_at: str = convert_to_datetime(raw_data.created_at)
    updated_at: str = convert_to_datetime(raw_data.updated_at)

    record_to_be_added = {
        "name": name,
        "address": address,
        "is_active": is_active,
        "created_at": created_at,
        "updated_at": updated_at,
        "hourly_rate": hourly_rate,
        "total_slots": total_slots,
    }
    new_parking_lots = models.ParkingLots(**record_to_be_added)
    db.add(new_parking_lots)
    db.commit()
    db.refresh(new_parking_lots)
    parking_lots_inserted_record = new_parking_lots.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"parking_lots_inserted_record": parking_lots_inserted_record},
    }
    return res


async def put_parking_lots_id(db: Session, raw_data: schemas.PutParkingLotsId):
    id: int = raw_data.id
    name: str = raw_data.name
    address: str = raw_data.address
    total_slots: int = raw_data.total_slots
    hourly_rate: float = raw_data.hourly_rate
    is_active: int = raw_data.is_active
    created_at: str = convert_to_datetime(raw_data.created_at)
    updated_at: str = convert_to_datetime(raw_data.updated_at)

    query = db.query(models.ParkingLots)
    query = query.filter(and_(models.ParkingLots.id == id))
    parking_lots_edited_record = query.first()

    if parking_lots_edited_record:
        for key, value in {
            "id": id,
            "name": name,
            "address": address,
            "is_active": is_active,
            "created_at": created_at,
            "updated_at": updated_at,
            "hourly_rate": hourly_rate,
            "total_slots": total_slots,
        }.items():
            setattr(parking_lots_edited_record, key, value)

        db.commit()
        db.refresh(parking_lots_edited_record)

        parking_lots_edited_record = (
            parking_lots_edited_record.to_dict()
            if hasattr(parking_lots_edited_record, "to_dict")
            else vars(parking_lots_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"parking_lots_edited_record": parking_lots_edited_record},
    }
    return res


async def delete_parking_lots_id(db: Session, id: int):

    query = db.query(models.ParkingLots)
    query = query.filter(and_(models.ParkingLots.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        parking_lots_deleted = record_to_delete.to_dict()
    else:
        parking_lots_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"parking_lots_deleted": parking_lots_deleted},
    }
    return res


async def get_coupons(db: Session):

    query = db.query(models.Coupons)

    coupons_all = query.all()
    coupons_all = (
        [new_data.to_dict() for new_data in coupons_all] if coupons_all else coupons_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"coupons_all": coupons_all},
    }
    return res


async def delete_coupons_id(db: Session, id: int):

    query = db.query(models.Coupons)
    query = query.filter(and_(models.Coupons.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        coupons_deleted = record_to_delete.to_dict()
    else:
        coupons_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"coupons_deleted": coupons_deleted},
    }
    return res


async def get_vehicles(db: Session):

    query = db.query(models.Vehicles)

    vehicles_all = query.all()
    vehicles_all = (
        [new_data.to_dict() for new_data in vehicles_all]
        if vehicles_all
        else vehicles_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"vehicles_all": vehicles_all},
    }
    return res


async def delete_vehicles_id(db: Session, id: int):

    query = db.query(models.Vehicles)
    query = query.filter(and_(models.Vehicles.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        vehicles_deleted = record_to_delete.to_dict()
    else:
        vehicles_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"vehicles_deleted": vehicles_deleted},
    }
    return res


async def get_parking_lots(db: Session):

    query = db.query(models.ParkingLots)

    parking_lots_all = query.all()
    parking_lots_all = (
        [new_data.to_dict() for new_data in parking_lots_all]
        if parking_lots_all
        else parking_lots_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"parking_lots_all": parking_lots_all},
    }
    return res


async def put_parking_sessions_id(db: Session, raw_data: schemas.PutParkingSessionsId):
    id: int = raw_data.id
    vehicle_id: int = raw_data.vehicle_id
    slot_id: int = raw_data.slot_id
    user_id: int = raw_data.user_id
    check_in_time: str = convert_to_datetime(raw_data.check_in_time)
    check_out_time: str = convert_to_datetime(raw_data.check_out_time)
    status: str = raw_data.status
    calculated_duration_minutes: int = raw_data.calculated_duration_minutes
    base_cost: float = raw_data.base_cost
    final_cost: float = raw_data.final_cost
    created_at: str = convert_to_datetime(raw_data.created_at)
    updated_at: str = convert_to_datetime(raw_data.updated_at)

    query = db.query(models.ParkingSessions)
    query = query.filter(and_(models.ParkingSessions.id == id))
    parking_sessions_edited_record = query.first()

    if parking_sessions_edited_record:
        for key, value in {
            "id": id,
            "status": status,
            "slot_id": slot_id,
            "user_id": user_id,
            "base_cost": base_cost,
            "created_at": created_at,
            "final_cost": final_cost,
            "updated_at": updated_at,
            "vehicle_id": vehicle_id,
            "check_in_time": check_in_time,
            "check_out_time": check_out_time,
            "calculated_duration_minutes": calculated_duration_minutes,
        }.items():
            setattr(parking_sessions_edited_record, key, value)

        db.commit()
        db.refresh(parking_sessions_edited_record)

        parking_sessions_edited_record = (
            parking_sessions_edited_record.to_dict()
            if hasattr(parking_sessions_edited_record, "to_dict")
            else vars(parking_sessions_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"parking_sessions_edited_record": parking_sessions_edited_record},
    }
    return res


async def post_users(db: Session, raw_data: schemas.PostUsers):
    email: str = raw_data.email
    password_hash: str = raw_data.password_hash
    first_name: str = raw_data.first_name
    last_name: str = raw_data.last_name
    phone_number: str = raw_data.phone_number
    role: str = raw_data.role
    status: str = raw_data.status
    is_verified: int = raw_data.is_verified
    created_at: str = convert_to_datetime(raw_data.created_at)
    updated_at: str = convert_to_datetime(raw_data.updated_at)

    record_to_be_added = {
        "role": role,
        "email": email,
        "status": status,
        "last_name": last_name,
        "created_at": created_at,
        "first_name": first_name,
        "updated_at": updated_at,
        "is_verified": is_verified,
        "phone_number": phone_number,
        "password_hash": password_hash,
    }
    new_users = models.Users(**record_to_be_added)
    db.add(new_users)
    db.commit()
    db.refresh(new_users)
    users_inserted_record = new_users.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_inserted_record": users_inserted_record},
    }
    return res
