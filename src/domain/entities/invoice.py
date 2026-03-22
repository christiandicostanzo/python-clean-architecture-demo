import uuid
from datetime import datetime
from sqlalchemy import String, Float, DateTime, ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship
from application.config.database import Base


class Invoice(Base):
    __tablename__ = "invoices"

    id: Mapped[str] = mapped_column(
        String(36), primary_key=True, default=lambda: str(uuid.uuid4())
    )
    description: Mapped[str] = mapped_column(String(300), nullable=False)
    amount: Mapped[float] = mapped_column(Float, nullable=False)
    issued_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)
    status: Mapped[str] = mapped_column(String(10), nullable=False)
    student_id: Mapped[str] = mapped_column(
        String(36), ForeignKey("students.id"), nullable=False
    )
    school_id: Mapped[str] = mapped_column(
        String(36), ForeignKey("schools.id"), nullable=False
    )

    student: Mapped["Student"] = relationship(
        "Student", back_populates="invoices", lazy="noload"
    )
    school: Mapped["School"] = relationship(
        "School", back_populates="invoices", lazy="noload"
    )

    def __repr__(self):
        return f"<Invoice(id={self.id}, amount={self.amount}, description={self.description})>"


class InvoiceStatus:
    PENDING = "PENDING"
    PAID = "PAID"
