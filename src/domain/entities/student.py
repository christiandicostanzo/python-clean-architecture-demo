import uuid
from sqlalchemy import String, ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship
from application.config.database import Base


class Student(Base):
    __tablename__ = "students"

    id: Mapped[str] = mapped_column(String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    full_name: Mapped[str] = mapped_column(String(100), nullable=False)
    curp: Mapped[str] = mapped_column(String(18), nullable=False)
    email: Mapped[str] = mapped_column(String(150), unique=True, nullable=False)
    school_id: Mapped[str] = mapped_column(String(36), ForeignKey("schools.id"), nullable=False)

    school: Mapped["School"] = relationship("School", back_populates="students", lazy="noload")
    invoices: Mapped[list["Invoice"]] = relationship("Invoice", back_populates="student", lazy="noload")

    def __repr__(self):
        return f"<Student(id={self.id}, full_name={self.full_name})>"
