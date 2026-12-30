from typing import ClassVar, Literal

from chift.api.mixins import (
    CreateMixin,
    DeleteMixin,
    ListMixin,
    PaginationMixin,
    ReadMixin,
    UpdateMixin,
)
from chift.openapi.models import Account as AccountModel
from chift.openapi.models import AccountBalance as AccountBalanceModel
from chift.openapi.models import AccountingInvoicePayment, AccountingPayment
from chift.openapi.models import (
    AnalyticAccountMultiPlan as AnalyticAccountMultiPlanModel,
)
from chift.openapi.models import AnalyticPlan as AnalyticPlanModel
from chift.openapi.models import Attachment as AttachmentModel
from chift.openapi.models import BankAccount as BankAccountModel
from chift.openapi.models import BankStatement as BankStatementModel
from chift.openapi.models import BookYear as BookYearModel
from chift.openapi.models import Client as ClientModel
from chift.openapi.models import Employee as EmployeeModel
from chift.openapi.models import Expense as ExpenseModel
from chift.openapi.models import ExpenseCategory as ExpenseCategoryModel
from chift.openapi.models import FinancialEntry as FinancialEntryModel
from chift.openapi.models import Folder as FolderModel
from chift.openapi.models import InvoiceAccounting as InvoiceAccountingModel
from chift.openapi.models import (
    InvoiceMultiPlanAccounting as InvoiceMultiPlanAccountingModel,
)
from chift.openapi.models import Journal as JournalModel
from chift.openapi.models import JournalEntry as JournalEntryModel
from chift.openapi.models import Matching as MatchingModel
from chift.openapi.models import MiscellaneousOperation as MiscellaneousOperationModel
from chift.openapi.models import MultipleMatching as MultipleMatchingModel
from chift.openapi.models import Outstanding as OutstandingModel
from chift.openapi.models import Supplier as SupplierModel
from chift.openapi.models import TaxAccounting as TaxAccountingModel


class AccountingRouter:
    def __init__(self, consumer_id, connection_id):
        self.AnalyticPlan = AnalyticPlan(consumer_id, connection_id)
        self.AnalyticAccountMultiPlan = AnalyticAccountMultiPlan(
            consumer_id, connection_id
        )
        self.Tax = Tax(consumer_id, connection_id)
        self.Account = Account(consumer_id, connection_id)
        self.MiscellaneousOperation = MiscellaneousOperation(consumer_id, connection_id)
        self.Client = Client(consumer_id, connection_id)
        self.Supplier = Supplier(consumer_id, connection_id)
        self.Employee = Employee(consumer_id, connection_id)
        self.Invoice = Invoice(consumer_id, connection_id)
        self.InvoiceMultiPlan = InvoiceMultiPlan(consumer_id, connection_id)
        self.JournalEntry = JournalEntry(consumer_id, connection_id)
        self.FinancialEntry = FinancialEntry(consumer_id, connection_id)
        self.Outstanding = Outstanding(consumer_id, connection_id)
        self.Journal = Journal(consumer_id, connection_id)
        self.Entry = Entry(consumer_id, connection_id)
        self.EntryMatching = EntryMatching(consumer_id, connection_id)
        self.MultipleEntryMatching = MultipleEntryMatching(consumer_id, connection_id)
        self.Attachment = Attachment(consumer_id, connection_id)
        self.BankAccount = BankAccount(consumer_id, connection_id)
        self.BankTransaction = BankTransaction(consumer_id, connection_id)
        self.Custom = Custom(consumer_id, connection_id)
        self.Balance = Balance(consumer_id, connection_id)
        self.Payment = Payment(consumer_id, connection_id)
        self.InvoicePayment = InvoicePayment(consumer_id, connection_id)
        self.BookYear = BookYear(consumer_id, connection_id)
        self.Expense = Expense(consumer_id, connection_id)
        self.ExpenseCategory = ExpenseCategory(consumer_id, connection_id)
        self.Folder = Folder(consumer_id, connection_id)
        self.Batch = Batch(consumer_id, connection_id)


class AnalyticPlan(PaginationMixin[AnalyticPlanModel]):
    chift_vertical: ClassVar = "accounting"
    chift_model: ClassVar = "analytic-plans"
    model = AnalyticPlanModel


class AnalyticAccountMultiPlan(
    CreateMixin[AnalyticAccountMultiPlanModel],
    ReadMixin[AnalyticAccountMultiPlanModel],
    UpdateMixin[AnalyticAccountMultiPlanModel],
    PaginationMixin[AnalyticAccountMultiPlanModel],
):
    chift_vertical: ClassVar = "accounting"
    chift_model: ClassVar = "analytic-accounts"
    model = AnalyticAccountMultiPlanModel

    def create(
        self,
        data,
        analytic_plan,
        client=None,
        params=None,
        client_request_id=None,
    ):
        return super().create(
            data=data,
            client=client,
            params=params,
            extra_path=f"multi-analytic-plans/{analytic_plan}",
        )

    def get(
        self,
        chift_id: str,
        analytic_plan: str,
        client=None,
        params=None,
    ) -> AnalyticAccountMultiPlanModel:
        return super().get(
            chift_id=chift_id,
            client=client,
            params=params,
            extra_path=f"multi-analytic-plans/{analytic_plan}",
        )

    def update(
        self,
        chift_id: str,
        analytic_plan: str,
        data,
        client=None,
        params=None,
        client_request_id=None,
    ):
        return super().update(
            chift_id=chift_id,
            data=data,
            client=client,
            extra_path=f"multi-analytic-plans/{analytic_plan}",
        )

    def all(self, params=None, client=None, limit=None, page_size=None):
        return super().all(
            params=params,
            limit=limit,
            page_size=page_size,
            client=client,
            extra_path="multi-analytic-plans",
        )


class Tax(PaginationMixin[TaxAccountingModel]):
    chift_vertical: ClassVar = "accounting"
    chift_model: ClassVar = "vat-codes"
    model = TaxAccountingModel


class MiscellaneousOperation(
    ReadMixin[MiscellaneousOperationModel],
    PaginationMixin[MiscellaneousOperationModel],
    CreateMixin[MiscellaneousOperationModel],
):
    chift_vertical: ClassVar = "accounting"
    chift_model: ClassVar = "miscellaneous-operation"
    model = MiscellaneousOperationModel


class Account(
    ReadMixin[AccountModel],
    PaginationMixin[AccountModel],
    CreateMixin[AccountModel],
):
    chift_vertical: ClassVar = "accounting"
    chift_model: ClassVar = "chart-of-accounts"
    chift_model_create: ClassVar = "accounts"
    model = AccountModel


class Supplier(
    ReadMixin[SupplierModel],
    PaginationMixin[SupplierModel],
    CreateMixin[SupplierModel],
    UpdateMixin[SupplierModel],
):
    chift_vertical: ClassVar = "accounting"
    chift_model: ClassVar = "suppliers"
    model = SupplierModel


class Client(
    ReadMixin[ClientModel],
    PaginationMixin[ClientModel],
    CreateMixin[ClientModel],
    UpdateMixin[ClientModel],
):
    chift_vertical: ClassVar = "accounting"
    chift_model: ClassVar = "clients"
    model = ClientModel


class Invoice(
    ReadMixin[InvoiceAccountingModel],
    PaginationMixin[InvoiceAccountingModel],
    CreateMixin[InvoiceAccountingModel],
):
    chift_vertical: ClassVar = "accounting"
    chift_model: ClassVar = "invoices"
    model = InvoiceAccountingModel

    def all(self, invoice_type, params=None, client=None, limit=None, page_size=None):
        return super().all(
            params=params,
            limit=limit,
            page_size=page_size,
            client=client,
            extra_path=f"type/{invoice_type}",
        )

    def iter_all(
        self, invoice_type, params=None, client=None, limit=None, page_size=None
    ):
        return super().iter_all(
            params=params,
            limit=limit,
            page_size=page_size,
            client=client,
            extra_path=f"type/{invoice_type}",
        )


class InvoiceMultiPlan(
    ReadMixin[InvoiceMultiPlanAccountingModel],
    PaginationMixin[InvoiceMultiPlanAccountingModel],
    CreateMixin[InvoiceMultiPlanAccountingModel],
):
    chift_vertical: ClassVar = "accounting"
    chift_model: ClassVar = "invoices/multi-analytic-plans"
    model = InvoiceMultiPlanAccountingModel

    def all(self, invoice_type, params=None, client=None, limit=None, page_size=None):
        return super().all(
            params=params,
            limit=limit,
            page_size=page_size,
            client=client,
            extra_path=f"type/{invoice_type}",
        )


# deprecated
class JournalEntry(
    PaginationMixin[JournalEntryModel],
    CreateMixin[JournalEntryModel],
):
    chift_vertical: ClassVar = "accounting"
    chift_model: ClassVar = "journal/entries"
    model = JournalEntryModel


class Entry(
    ReadMixin[JournalEntryModel],
    PaginationMixin[JournalEntryModel],
    CreateMixin[JournalEntryModel],
):
    chift_vertical: ClassVar = "accounting"
    chift_model: ClassVar = "journal-entries"
    model = JournalEntryModel

    def get(self, chift_id: str, client=None, params=None) -> JournalEntryModel:
        return super().get(
            chift_id=chift_id,
            client=client,
            params=params,
            chift_model="journal/entries",
        )

    def iter_all(
        self,
        params=None,
        client=None,
        map_model: Literal[True] = True,
        limit=None,
        page_size=None,
    ):
        return super().iter_all(
            params=params,
            client=client,
            map_model=map_model,
            limit=limit,
            page_size=page_size,
            chift_model="journal/entries/multi-analytic-plans",
        )

    def all(
        self,
        params=None,
        client=None,
        map_model: Literal[True] = True,
        limit=None,
        raw_data: Literal[False] = False,
        page_size=None,
    ):
        return super().all(
            params=params,
            client=client,
            map_model=map_model,
            limit=limit,
            page_size=page_size,
            raw_data=raw_data,
            chift_model="journal/entries/multi-analytic-plans",
        )


class FinancialEntry(
    CreateMixin[FinancialEntryModel],
):
    chift_vertical: ClassVar = "accounting"
    chift_model: ClassVar = "financial-entries"
    model = FinancialEntryModel


class Outstanding(
    PaginationMixin[OutstandingModel],
):
    chift_vertical: ClassVar = "accounting"
    chift_model: ClassVar = "outstandings"
    model = OutstandingModel


class Journal(
    CreateMixin[JournalModel],
    PaginationMixin[JournalModel],
    ReadMixin[JournalModel],
):
    chift_vertical: ClassVar = "accounting"
    chift_model: ClassVar = "journals"
    chift_model_create: ClassVar = "journal"
    model = JournalModel


class EntryMatching(CreateMixin[MatchingModel]):
    chift_vertical: ClassVar = "accounting"
    chift_model: ClassVar = "matching"
    model = MatchingModel


class MultipleEntryMatching(CreateMixin[MultipleMatchingModel]):
    chift_vertical: ClassVar = "accounting"
    chift_model: ClassVar = "matching-multiple"
    model = MultipleMatchingModel


class Employee(PaginationMixin[EmployeeModel]):
    chift_vertical: ClassVar = "accounting"
    chift_model: ClassVar = "employees"
    model = EmployeeModel


class Attachment(CreateMixin[MatchingModel], PaginationMixin[AttachmentModel]):
    chift_vertical: ClassVar = "accounting"
    chift_model: ClassVar = "attachments"
    model = AttachmentModel

    def create(self, invoice_id, data, client=None, params=None):
        return super().create(
            data=data,
            client=client,
            params=params,
            map_model=False,
            chift_model="invoices",
            extra_path=f"pdf/{invoice_id}",
        )

    def upload(self, data, client=None, params=None):
        """Upload a standalone attachment/document (POST accounting/attachments)."""
        return super().create(
            data=data,
            client=client,
            params=params,
            map_model=False,
            chift_model="attachments",
        )


class BankAccount(CreateMixin[BankAccountModel], PaginationMixin[BankAccountModel]):
    chift_vertical: ClassVar = "accounting"
    chift_model: ClassVar = "bank-accounts"
    model = BankAccountModel


class BankTransaction(CreateMixin[BankStatementModel]):
    chift_vertical: ClassVar = "accounting"
    chift_model: ClassVar = "bank-transactions"
    model = BankStatementModel


class BookYear(PaginationMixin[BookYearModel]):
    chift_vertical: ClassVar = "accounting"
    chift_model: ClassVar = "bookyears"
    model = BookYearModel


class Balance(CreateMixin[AccountBalanceModel]):
    chift_vertical: ClassVar = "accounting"
    chift_model: ClassVar = "chart-of-accounts/balance"
    model = AccountBalanceModel


class Custom(ReadMixin, CreateMixin, UpdateMixin, PaginationMixin, DeleteMixin):
    chift_vertical: ClassVar = "accounting"
    chift_model: ClassVar = "custom"

    def all(self, custom_path, params=None, client=None, limit=None, page_size=None):
        return super().all(
            params=params,
            map_model=False,
            client=client,
            limit=limit,
            page_size=page_size,
            extra_path=custom_path,
        )

    def create(self, custom_path, data, client=None, params=None):
        return super().create(
            data, map_model=False, client=client, params=params, extra_path=custom_path
        )

    def update(self, custom_path, chift_id, data, client=None, params=None):
        return super().update(
            None,
            data,
            map_model=False,
            client=client,
            params=params,
            extra_path=f"{custom_path}/{chift_id}",
        )

    def get(self, custom_path, chift_id, params=None, client=None):
        return super().get(
            chift_id=None,
            map_model=False,
            params=params,
            client=client,
            extra_path=f"{custom_path}/{chift_id}",
        )

    def delete(self, custom_path, chift_id, client=None, params=None):
        return super().delete(
            chift_id=None,
            client=client,
            params=params,
            extra_path=f"{custom_path}/{chift_id}",
        )


class Payment(ReadMixin[AccountingPayment]):
    chift_vertical: ClassVar = "accounting"
    chift_model: ClassVar = "invoices/id"
    model = AccountingPayment

    def get(self, invoice_id, params=None, client=None):
        return super().get(
            invoice_id, client=client, params=params, extra_path="payments"
        )


class InvoicePayment(
    CreateMixin[AccountingInvoicePayment],
    DeleteMixin[AccountingInvoicePayment],
):
    chift_vertical: ClassVar = "accounting"
    chift_model: ClassVar = "invoices/payments"
    model = AccountingInvoicePayment

    def create(
        self, data, client=None, params=None, client_request_id=None
    ) -> AccountingInvoicePayment:
        """Records a payment on one or more invoices.

        Each of the returned ``items`` has the ``payment_id`` created for an ``invoice_id``.
        ``payment_id`` is ``None`` when the payment was recorded but the accounting system
        did not return its id: do not send the payment again.
        """
        return super().create(
            data,
            client=client,
            params=params,
            client_request_id=client_request_id,
        )

    def delete(
        self,
        invoice_id: str,
        payment_id: str,
        client=None,
        params=None,
        client_request_id=None,
    ) -> bool:
        """Removes a payment from an invoice, which is open again for its amount."""
        return super().delete(
            invoice_id,
            client=client,
            params=params,
            client_request_id=client_request_id,
            chift_model="invoices",
            extra_path=f"payments/{payment_id}",
        )


class Expense(
    CreateMixin[ExpenseModel],
):
    chift_vertical: ClassVar = "accounting"
    chift_model: ClassVar = "expenses"
    model = ExpenseModel


class ExpenseCategory(PaginationMixin[ExpenseCategoryModel]):
    chift_vertical: ClassVar = "accounting"
    chift_model: ClassVar = "expense-categories"
    model = ExpenseCategoryModel


class Folder(ListMixin[FolderModel]):
    chift_vertical: ClassVar = "accounting"
    chift_model: ClassVar = "folders"
    model = FolderModel


class Batch(CreateMixin):
    chift_vertical: ClassVar = "accounting"
    chift_model: ClassVar = "batch"

    def create(self, model, data, client=None, params=None):
        return super().create(
            data=data, client=client, params=params, map_model=False, extra_path=model
        )
