from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple,Union

import re

class UserInfo(BaseModel):
    user_name: Optional[str]=None
    age: Optional[Union[int, float]]=None
    address: Optional[str]=None
    password: Optional[str]=None


class ReadUserInfo(BaseModel):
    user_name: Optional[str]=None
    age: Optional[Union[int, float]]=None
    address: Optional[str]=None
    password: Optional[str]=None
    class Config:
        from_attributes = True


class Books(BaseModel):
    book_id: int
    book_name: Optional[str]=None


class ReadBooks(BaseModel):
    book_id: int
    book_name: Optional[str]=None
    class Config:
        from_attributes = True


class Orders(BaseModel):
    customer_id: Optional[Union[int, float]]=None
    book_id: Optional[Union[int, float]]=None


class ReadOrders(BaseModel):
    customer_id: Optional[Union[int, float]]=None
    book_id: Optional[Union[int, float]]=None
    class Config:
        from_attributes = True




class PostUserInfo(BaseModel):
    user_name: Optional[str]=None
    age: Optional[Union[int, float]]=None
    address: Optional[str]=None
    password: Optional[str]=None

    class Config:
        from_attributes = True



class PostBooks(BaseModel):
    book_id: Union[int, float] = Field(...)
    book_name: Optional[str]=None

    class Config:
        from_attributes = True



class PutUserInfoId(BaseModel):
    id: Union[int, float] = Field(...)
    user_name: Optional[str]=None
    age: Optional[Union[int, float]]=None
    address: Optional[str]=None
    password: Optional[str]=None

    class Config:
        from_attributes = True



class PutBooksBookId(BaseModel):
    book_id: Union[int, float] = Field(...)
    book_name: Optional[str]=None

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class DeleteBooksBookIdQueryParams(BaseModel):
    """Query parameter validation for delete_books_book_id"""
    book_id: Optional[Union[int, float]] = Field(None)

    class Config:
        populate_by_name = True


class GetBooksBookIdQueryParams(BaseModel):
    """Query parameter validation for get_books_book_id"""
    book_id: Optional[Union[int, float]] = Field(None)

    class Config:
        populate_by_name = True


class DeleteUserInfoIdQueryParams(BaseModel):
    """Query parameter validation for delete_user_info_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetUserInfoIdQueryParams(BaseModel):
    """Query parameter validation for get_user_info_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True
