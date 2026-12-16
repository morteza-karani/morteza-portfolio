"""Pydantic schemas used for request validation and response serialization."""

from datetime import datetime
from typing import Literal

from pydantic import BaseModel, ConfigDict, EmailStr, Field


# ---------------------------------------------------------------- contact ---

class ContactMessageCreate(BaseModel):
    name: str = Field(min_length=1, max_length=100, examples=["Jane Smith"])
    email: EmailStr = Field(examples=["jane@company.com"])
    service: str = Field(min_length=1, max_length=100, examples=["Backend / API"])
    message: str = Field(min_length=5, max_length=3000, examples=["We need an API for ..."])
    lang: Literal["en", "fa"] = "en"


class ContactMessageCreated(BaseModel):
    ok: bool = True
    reference: str = Field(examples=["MSG-3F9C2A71"])
    detail: str


class MessageOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    reference: str
    name: str
    email: str
    service: str
    message: str
    lang: str
    is_read: bool
    created_at: datetime


class MessagePage(BaseModel):
    total: int
    unread: int
    limit: int
    offset: int
    items: list[MessageOut]


class MessageUpdate(BaseModel):
    is_read: bool


# ---------------------------------------------------------------- content ---

class ServiceOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    position: int
    badge: str
    icon: str
    title_en: str
    title_fa: str
    desc_en: str
    desc_fa: str
    tags: list[str]


class ProjectOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    position: int
    title: str
    type_en: str
    type_fa: str
    desc_en: str
    desc_fa: str
    visual: str
    label_en: str
    label_fa: str
    tags: list[str]


class SiteConfigOut(BaseModel):
    email: str
    whatsapp: str


class SiteConfigUpdate(BaseModel):
    email: EmailStr | None = None
    whatsapp: str | None = Field(default=None, max_length=32)


# ------------------------------------------------------------------ admin ---

class StatsOut(BaseModel):
    total_messages: int
    unread_messages: int
    last_7_days: int


class DeletedOut(BaseModel):
    ok: bool = True
    detail: str
