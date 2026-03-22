import uuid
from typing import TYPE_CHECKING
from sqlalchemy import String
from sqlalchemy.orm import Mapped, mapped_column, relationship
from application.config.database import Base

if TYPE_CHECKING:
    from domain.entities.student import Student
    from domain.entities.invoice import Invoice


class School(Base):
    __tablename__ = "schools"

    id: Mapped[str] = mapped_column(String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    name: Mapped[str] = mapped_column(String(200), nullable=False)
    cct: Mapped[str] = mapped_column(String(10), nullable=True)

    students: Mapped[list["Student"]] = relationship("Student", back_populates="school", lazy="noload")
    invoices: Mapped[list["Invoice"]] = relationship("Invoice", back_populates="school", lazy="noload")

    def __repr__(self):
        return f"<School(id={self.id}, name={self.name})>"
