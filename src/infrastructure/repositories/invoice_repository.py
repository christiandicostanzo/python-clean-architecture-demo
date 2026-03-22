from sqlalchemy import func
from sqlalchemy.orm import Session, joinedload
from domain.entities.invoice import Invoice, InvoiceStatus
from domain.interfaces.repositories.i_invoice_repository import IInvoiceRepository


class InvoiceRepository(IInvoiceRepository):
    def __init__(self, session: Session):
        self.session = session

    def create(self, invoice: Invoice) -> Invoice:
        self.session.add(invoice)
        self.session.commit()
        self.session.refresh(invoice)
        return invoice

    def get_by_id(self, invoice_id: str) -> Invoice | None:
        return (
            self.session.query(Invoice)
            .options(joinedload(Invoice.student), joinedload(Invoice.school))
            .filter(Invoice.id == invoice_id)
            .first()
        )

    def get_total_amount_by_school(self, school_id: str) -> float:
        result = (
            self.session.query(func.coalesce(func.sum(Invoice.amount), 0))
            .filter(
                Invoice.school_id == school_id,
                Invoice.status.in_([InvoiceStatus.PENDING, InvoiceStatus.PAID]),
            )
            .scalar()
        )
        return float(result)

    def get_pending_amount_by_school(self, school_id: str) -> float:
        result = (
            self.session.query(func.coalesce(func.sum(Invoice.amount), 0))
            .filter(
                Invoice.school_id == school_id, Invoice.status == InvoiceStatus.PENDING
            )
            .scalar()
        )
        return float(result)

    def get_paid_amount_by_school(self, school_id: str) -> float:
        result = (
            self.session.query(func.coalesce(func.sum(Invoice.amount), 0))
            .filter(
                Invoice.school_id == school_id, Invoice.status == InvoiceStatus.PAID
            )
            .scalar()
        )
        return float(result)

    def get_paid_amount_by_student(self, student_id: str) -> float:
        result = (
            self.session.query(func.coalesce(func.sum(Invoice.amount), 0))
            .filter(
                Invoice.student_id == student_id, Invoice.status == InvoiceStatus.PAID
            )
            .scalar()
        )
        return float(result)

    def get_pending_amount_by_student(self, student_id: str) -> float:
        result = (
            self.session.query(func.coalesce(func.sum(Invoice.amount), 0))
            .filter(
                Invoice.student_id == student_id,
                Invoice.status == InvoiceStatus.PENDING,
            )
            .scalar()
        )
        return float(result)
