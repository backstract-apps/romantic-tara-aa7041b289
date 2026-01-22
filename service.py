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
        return datetime.now()
    if not date_string.strip():
        return datetime.now()
    from fastapi import HTTPException

    # ISO format with timezone handling
    if "T" in date_string:
        try:
            return datetime.fromisoformat(date_string.replace("Z", "+00:00"))
        except ValueError:
            pass
    # supported datetime formats
    formats_to_try = [
        "%Y-%m-%dT%H:%M:%S.%f",
        "%Y-%m-%dT%H:%M:%S",
        "%Y-%m-%d %H:%M:%S.%f",
        "%Y-%m-%d %H:%M:%S",
        "%Y-%m-%d",
        "%d-%m-%YT%H:%M:%S",
        "%d-%m-%Y %H:%M:%S",
        "%d-%m-%Y",
    ]
    for fmt in formats_to_try:
        try:
            return datetime.strptime(date_string, fmt)
        except ValueError:
            continue

    raise HTTPException(
        status_code=422,
        detail=f"Improper format in datetime: {date_string}. Expected formats: ISO 8601, YYYY-MM-DD [HH:MM:SS[.ffffff]], or DD-MM-YYYY [HH:MM:SS]",
    )


async def get_orders_all(request: Request, db: Session):

    query = db.query(models.Orders)

    data = query.all()
    data = [new_data.to_dict() for new_data in data] if data else data

    res = {
        "status": 200,
        "message": "The request has been successfully processed",
        "data": {"data": data},
    }
    return res


async def post_user_info(
    request: Request,
    db: Session,
    raw_data: schemas.PostUserInfo,
):
    user_name: str = raw_data.user_name
    age: Union[int, float] = raw_data.age
    address: str = raw_data.address
    password: str = raw_data.password

    record_to_be_added = {
        "age": age,
        "address": address,
        "password": password,
        "user_name": user_name,
    }
    new_user_info = models.UserInfo(**record_to_be_added)
    db.add(new_user_info)
    db.commit()
    db.refresh(new_user_info)
    user_info_inserted_record = new_user_info.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"user_info_inserted_record": user_info_inserted_record},
    }
    return res


async def post_books(
    request: Request,
    db: Session,
    raw_data: schemas.PostBooks,
):
    book_id: Union[int, float] = raw_data.book_id
    book_name: str = raw_data.book_name

    record_to_be_added = {"book_id": book_id, "book_name": book_name}
    new_books = models.Books(**record_to_be_added)
    db.add(new_books)
    db.commit()
    db.refresh(new_books)
    books_inserted_record = new_books.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"books_inserted_record": books_inserted_record},
    }
    return res


async def delete_books_book_id(
    request: Request, db: Session, book_id: Union[int, float]
):

    query = db.query(models.Books)
    query = query.filter(and_(models.Books.book_id == book_id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        books_deleted = record_to_delete.to_dict()
    else:
        books_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"books_deleted": books_deleted},
    }
    return res


async def get_books_book_id(request: Request, db: Session, book_id: Union[int, float]):

    query = db.query(models.Books)
    query = query.filter(and_(models.Books.book_id == book_id))

    books_one = query.first()

    books_one = (
        (books_one.to_dict() if hasattr(books_one, "to_dict") else vars(books_one))
        if books_one
        else books_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"books_one": books_one},
    }
    return res


async def put_user_info_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutUserInfoId,
):
    id: Union[int, float] = raw_data.id
    user_name: str = raw_data.user_name
    age: Union[int, float] = raw_data.age
    address: str = raw_data.address
    password: str = raw_data.password

    query = db.query(models.UserInfo)
    query = query.filter(and_(models.UserInfo.id == id))
    user_info_edited_record = query.first()

    if user_info_edited_record:
        for key, value in {
            "id": id,
            "age": age,
            "address": address,
            "password": password,
            "user_name": user_name,
        }.items():
            setattr(user_info_edited_record, key, value)

        db.commit()

        db.refresh(user_info_edited_record)

        user_info_edited_record = (
            user_info_edited_record.to_dict()
            if hasattr(user_info_edited_record, "to_dict")
            else vars(user_info_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"user_info_edited_record": user_info_edited_record},
    }
    return res


async def delete_user_info_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.UserInfo)
    query = query.filter(and_(models.UserInfo.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        user_info_deleted = record_to_delete.to_dict()
    else:
        user_info_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"user_info_deleted": user_info_deleted},
    }
    return res


async def get_user_info_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.UserInfo)
    query = query.filter(and_(models.UserInfo.id == id))

    user_info_one = query.first()

    user_info_one = (
        (
            user_info_one.to_dict()
            if hasattr(user_info_one, "to_dict")
            else vars(user_info_one)
        )
        if user_info_one
        else user_info_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"user_info_one": user_info_one},
    }
    return res


async def get_user_info(request: Request, db: Session):

    query = db.query(models.UserInfo)

    user_info_all = query.all()
    user_info_all = (
        [new_data.to_dict() for new_data in user_info_all]
        if user_info_all
        else user_info_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"user_info_all": user_info_all},
    }
    return res


async def get_books(request: Request, db: Session):

    query = db.query(models.Books)

    books_all = query.all()
    books_all = (
        [new_data.to_dict() for new_data in books_all] if books_all else books_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"books_all": books_all},
    }
    return res


async def put_books_book_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutBooksBookId,
):
    book_id: Union[int, float] = raw_data.book_id
    book_name: str = raw_data.book_name

    query = db.query(models.Books)
    query = query.filter(and_(models.Books.book_id == book_id))
    books_edited_record = query.first()

    if books_edited_record:
        for key, value in {"book_id": book_id, "book_name": book_name}.items():
            setattr(books_edited_record, key, value)

        db.commit()

        db.refresh(books_edited_record)

        books_edited_record = (
            books_edited_record.to_dict()
            if hasattr(books_edited_record, "to_dict")
            else vars(books_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"books_edited_record": books_edited_record},
    }
    return res
