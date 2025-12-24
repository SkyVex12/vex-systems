from sqlalchemy import String, DateTime, Text, Integer, func
from sqlalchemy.orm import Mapped, mapped_column
from sqlalchemy.dialects.sqlite import JSON as SQLITE_JSON
from sqlalchemy.dialects.postgresql import JSONB
from sqlalchemy import JSON
from .session import Base

def json_column():
    # Works on both SQLite and Postgres; SQLAlchemy chooses best available.
    return mapped_column(JSON().with_variant(SQLITE_JSON, "sqlite").with_variant(JSONB, "postgresql"), nullable=False, default=dict)

class Lead(Base):
    __tablename__ = "leads"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    email: Mapped[str] = mapped_column(String(320), unique=True, index=True)
    name: Mapped[str | None] = mapped_column(String(200), nullable=True)
    company: Mapped[str | None] = mapped_column(String(200), nullable=True)
    source: Mapped[str | None] = mapped_column(String(200), nullable=True)
    status: Mapped[str] = mapped_column(String(50), default="new", index=True)
    meta: Mapped[dict] = json_column()
    created_at: Mapped[str] = mapped_column(DateTime(timezone=True), server_default=func.now())
    updated_at: Mapped[str] = mapped_column(DateTime(timezone=True), server_default=func.now(), onupdate=func.now())

class Event(Base):
    __tablename__ = "events"

    id: Mapped[str] = mapped_column(String(64), primary_key=True)  # uuid or ULID
    type: Mapped[str] = mapped_column(String(120), index=True)
    session_id: Mapped[str | None] = mapped_column(String(64), nullable=True, index=True)
    payload: Mapped[dict] = json_column()
    created_at: Mapped[str] = mapped_column(DateTime(timezone=True), server_default=func.now())

class AutomationRun(Base):
    __tablename__ = "automation_runs"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    workflow: Mapped[str] = mapped_column(String(120), index=True)
    status: Mapped[str] = mapped_column(String(30), index=True, default="success")
    error: Mapped[str | None] = mapped_column(Text, nullable=True)
    input_payload: Mapped[dict] = json_column()
    output_payload: Mapped[dict] = json_column()
    created_at: Mapped[str] = mapped_column(DateTime(timezone=True), server_default=func.now())
