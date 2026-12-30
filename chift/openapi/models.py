import datetime
from enum import Enum
from typing import Generic, List, Optional, TypeVar

from pydantic import BaseModel, ConfigDict

from .openapi import AccessLinkItem
from .openapi import AccountBalance as AccountBalanceModel
from .openapi import (
    AccountingCategoryItem,
    AccountingInvoicePaymentOut,
    AccountingVatCode,
    AccountItem,
    AnalyticAccountItemOutMultiAnalyticPlans,
    AnalyticPlanItem,
    AttachmentItemOut,
    BalanceItemOut,
    BankAccountItemOut,
    BankingAccountItem,
    BankingCounterPartItem,
    BankingFinancialInstitutionItem,
    BankingOpeningBalanceItem,
    BankingTransactionItem,
    BankStatementItemOut,
)
from .openapi import BookYear as BookYearModel
from .openapi import (
    CategoryItem,
    ClientItemOut,
    ClosureItem,
    CommerceCustomerItem,
    CommerceLocationItemOut,
    CommerceProductItem,
    ConnectionItem,
    ConsumerItem,
    ContactItemOut,
    CountryItem,
    DataItem,
    DataItemOut,
    DataStoreItem,
    EmployeeItem,
    ExpenseCategoryItem,
    ExpenseItemOut,
    FinancialEntryItemOut,
    FinancialMovementItem,
    FolderItem,
    IntegrationItem,
    InvoiceItemOutMonoAnalyticPlan,
    InvoiceItemOutMultiAnalyticPlans,
    InvoiceItemOutSingle,
    InvoicingBankAccountItem,
    InvoicingBankTransactionItem,
    InvoicingPaymentItem,
    InvoicingPaymentMethodItem,
    InvoicingVatCode,
)
from .openapi import Journal as JournalModel
from .openapi import (
    JournalEntryMultiAnalyticPlan,
    LegalEntityItem,
    LinkItem,
    MatchingOut,
    MiscellaneousOperationOut,
    MultipleMatchingOut,
    OpportunityItem,
    OrderItemOut,
    OutstandingItem,
    PayableItem,
)
from .openapi import Payment as PaymentModel
from .openapi import PaymentItemOut, PaymentMethodItem
from .openapi import PaymentMethods as PaymentMethodsModel
from .openapi import (
    PayoutItemOut,
    PMSAccountingCategoryItem,
    PMSAccountingTransactionItem,
    PMSClosureItem,
    PMSCustomerItem,
    PMSInvoiceFullItem,
    PMSLocationItem,
    PMSOrderItem,
    PMSPaymentItem,
)
from .openapi import PMSPaymentMethods as PMSPaymentMethodsModel
from .openapi import (
    PMSTaxRateItem,
    POSCustomerItem,
    POSLocationItem,
    POSOrderItem,
    POSPaymentItem,
    POSProductItem,
    POSTaxRateItem,
    ProductCategoryItem,
    ProductItemOut,
    ReadFlowItem,
    ReadSyncItem,
    RefundItemOut,
    SalesItem,
    SpendManagementExpenseCategoryItem,
    SpendManagementSupplierItemOut,
    SupplierItemOut,
    SyncConsumerItem,
    TaxCodeItem,
    TaxRateItem,
    TransactionItemOut,
    VariantItem,
    WebhookInstanceGetItem,
    WebhookItem,
)

VarModel = TypeVar("VarModel", bound=BaseModel)

# UNPUBLISHED MODELS


class DatastoreColumn(BaseModel):
    name: str
    title: str
    type: str


class DatastoreDef(BaseModel):
    columns: List[DatastoreColumn]


class DatastoreModel(BaseModel):
    id: Optional[str] = None
    name: str
    definition: DatastoreDef


class LogType(str, Enum):
    INFO = "INFO"
    ERROR = "ERROR"
    WARNING = "WARNING"
    DEBUG = "DEBUG"


class ConsumerLog(BaseModel):
    logid: str
    type: LogType
    message: str
    when: datetime.datetime
    context: Optional[dict] = None

    model_config = ConfigDict(coerce_numbers_to_str=True)


class ExecutionType(str, Enum):
    CODE = "code"
    CHAIN = "chain"


class TriggerType(str, Enum):
    TIMER = "timer"
    EVENT = "event"


class FlowExecutionCode(BaseModel):
    code: str


class FlowExecutionChain(BaseModel):
    id: str


class FlowTriggerTimer(BaseModel):
    cronschedule: str = "*/5 * * * *"


class FlowTrigger(BaseModel):
    type: TriggerType
    data: Optional[FlowTriggerTimer] = None


class FlowConfig(BaseModel):
    definitionFields: Optional[List[dict]] = None
    doorkeyFields: Optional[List[dict]] = None
    customFields: Optional[List[dict]] = None
    datastores: Optional[List[DatastoreModel]] = []


# consumers


class Consumer(ConsumerItem, extra="allow"):
    connectionid: Optional[str] = None

    @property
    def invoicing(self):
        from chift.models.consumers.invoicing import (
            InvoicingRouter,
        )  # avoid circular import

        return InvoicingRouter(self.consumerid, self.connectionid)

    @property
    def accounting(self):
        from chift.models.consumers.accounting import (
            AccountingRouter,
        )  # avoid circular import

        return AccountingRouter(self.consumerid, self.connectionid)

    @property
    def pos(self):
        from chift.models.consumers.pos import PosRouter  # avoid circular import

        return PosRouter(self.consumerid, self.connectionid)

    @property
    def pms(self):
        from chift.models.consumers.pms import PmsRouter  # avoid circular import

        return PmsRouter(self.consumerid, self.connectionid)

    @property
    def commerce(self):
        from chift.models.consumers.commerce import (
            CommerceRouter,
        )  # avoid circular import

        return CommerceRouter(self.consumerid, self.connectionid)

    @property
    def payment(self):
        from chift.models.consumers.payment import (
            PaymentRouter,
        )  # avoid circular import

        return PaymentRouter(self.consumerid, self.connectionid)

    @property
    def banking(self):
        from chift.models.consumers.banking import (
            BankingRouter,
        )  # avoid circular import

        return BankingRouter(self.consumerid, self.connectionid)

    @property
    def spend_management(self):
        from chift.models.consumers.spend_management import (
            SpendManagementRouter,
        )  # avoid circular import

        return SpendManagementRouter(self.consumerid, self.connectionid)

    @property
    def custom(self):
        from chift.models.consumers.custom import CustomRouter  # avoid circular import

        return CustomRouter(self.consumerid, self.connectionid)

    @property
    def Connection(self):
        from chift.models.consumers.connection import (
            Connection,
        )  # avoid circular import

        return Connection(self.consumerid, self.connectionid)

    @property
    def Data(self):
        from chift.models.consumers.data import Data  # avoid circular import

        return Data(self.consumerid, self.connectionid)

    @property
    def Sync(self):
        from chift.models.consumers.sync import Sync  # avoid circular import

        return Sync(self.consumerid, self.connectionid)

    @property
    def Log(self):
        from chift.models.consumers.log import Log  # avoid circular import

        return Log(self.consumerid, self.connectionid)

    @property
    def AccessLink(self):
        from chift.models.consumers.access_link import (
            AccessLink,
        )  # avoid circular import

        return AccessLink(self.consumerid, self.connectionid)

    @property
    def EmailReminder(self):
        from chift.models.consumers.email_reminder import (
            EmailReminder,
        )  # avoid circular import

        return EmailReminder(self.consumerid, self.connectionid)


# access links


class AccessLink(AccessLinkItem):
    pass


# syncs


class Sync(ReadSyncItem):
    pass


class SyncConsumer(SyncConsumerItem):
    pass


# flow


class Flow(ReadFlowItem):
    pass


# datastores


class Datastore(DataStoreItem):
    pass


class DataIn(DataItem):
    pass


class Data(DataItemOut):
    id: Optional[str] = None


# webhook


class WebhookInstance(WebhookInstanceGetItem):
    pass


class WebhookType(WebhookItem):
    pass


# connections
class Connection(ConnectionItem):
    pass


class ConnectionLink(LinkItem):
    pass


# integrations
class Integration(IntegrationItem):
    pass


# invoicing


class Invoice(InvoiceItemOutSingle):
    pass


class Contact(ContactItemOut):
    pass


class Product(ProductItemOut):
    pass


class Opportunity(OpportunityItem):
    pass


class Tax(InvoicingVatCode):
    pass


class InvoicingPayment(InvoicingPaymentItem):
    pass


class InvoicingPaymentMethod(InvoicingPaymentMethodItem):
    pass


class InvoicingBankAccount(InvoicingBankAccountItem):
    pass


class InvoicingBankTransaction(InvoicingBankTransactionItem):
    pass


# accounting
class AnalyticPlan(AnalyticPlanItem):
    pass


class AnalyticAccountMultiPlan(AnalyticAccountItemOutMultiAnalyticPlans):
    pass


class TaxAccounting(AccountingVatCode):
    pass


class MiscellaneousOperation(MiscellaneousOperationOut):
    pass


class Account(AccountItem):
    pass


class Supplier(SupplierItemOut):
    pass


class Client(ClientItemOut):
    pass


class Employee(EmployeeItem):
    pass


class SpendLegalEntity(LegalEntityItem):
    pass


class SpendPayable(PayableItem):
    pass


class SpendFinancialMovement(FinancialMovementItem):
    pass


class SpendTaxCode(TaxCodeItem):
    pass


class SpendExpenseCategory(SpendManagementExpenseCategoryItem):
    pass


class SpendSupplier(SpendManagementSupplierItemOut):
    pass


class InvoiceAccounting(InvoiceItemOutMonoAnalyticPlan):
    pass


class InvoiceMultiPlanAccounting(InvoiceItemOutMultiAnalyticPlans):
    pass


class JournalEntry(JournalEntryMultiAnalyticPlan):
    pass


class FinancialEntry(FinancialEntryItemOut):
    pass


class Outstanding(OutstandingItem):
    pass


class Journal(JournalModel):
    pass


class BookYear(BookYearModel):
    pass


class Matching(MatchingOut):
    pass


class MultipleMatching(MultipleMatchingOut):
    pass


class Attachment(AttachmentItemOut):
    pass


class BankAccount(BankAccountItemOut):
    pass


class BankStatement(BankStatementItemOut):
    pass


class AccountBalance(AccountBalanceModel):
    pass


class AccountingInvoicePayment(AccountingInvoicePaymentOut):
    pass


class AccountingPayment(PaymentModel):
    pass


class Expense(ExpenseItemOut):
    pass


class ExpenseCategory(ExpenseCategoryItem):
    pass


class Folder(FolderItem):
    pass


# log
class Log(ConsumerLog):
    pass


# pos
class Customer(POSCustomerItem):
    pass


class PaymentMethods(PaymentMethodsModel):
    pass


class Sales(SalesItem):
    pass


class Payment(POSPaymentItem):
    pass


class Location(POSLocationItem):
    pass


class Order(POSOrderItem):
    pass


class Closure(ClosureItem):
    pass


class POSProductCategory(ProductCategoryItem):
    pass


class POSAccountingCategory(AccountingCategoryItem):
    pass


class POSProduct(POSProductItem):
    pass


class POSTax(POSTaxRateItem):
    pass


# pms


class PMSPaymentMethods(PMSPaymentMethodsModel):
    pass


class PMSPayment(PMSPaymentItem):
    pass


class PMSLocation(PMSLocationItem):
    pass


class PMSOrder(PMSOrderItem):
    pass


class PMSClosure(PMSClosureItem):
    pass


class PMSAccountingCategory(PMSAccountingCategoryItem):
    pass


class PMSInvoiceFull(PMSInvoiceFullItem):
    pass


class PMSCustomer(PMSCustomerItem):
    pass


class PMSTax(PMSTaxRateItem):
    pass


class PMSTransaction(PMSAccountingTransactionItem):
    pass


# e-commerce
class CommerceCustomer(CommerceCustomerItem):
    pass


class CommerceProduct(CommerceProductItem):
    pass


class CommerceLocation(CommerceLocationItemOut):
    pass


class CommerceOrder(OrderItemOut):
    pass


class CommerceVariant(VariantItem):
    pass


class CommercePaymentMethod(PaymentMethodItem):
    pass


class CommerceProductCategory(CategoryItem):
    pass


class CommerceCountry(CountryItem):
    pass


class CommerceTax(TaxRateItem):
    pass


# payment


class PaymentTransaction(TransactionItemOut):
    pass


class PaymentBalance(BalanceItemOut):
    pass


class PaymentPayment(PaymentItemOut):
    pass


class PaymentRefund(RefundItemOut):
    pass


class PaymentPayout(PayoutItemOut):
    pass


# Banking


class BankingFinancialInstitution(BankingFinancialInstitutionItem):
    pass


class BankingAccount(BankingAccountItem):
    pass


class BankingTransaction(BankingTransactionItem):
    pass


class BankingCounterpart(BankingCounterPartItem):
    pass


class BankingAttachment(AttachmentItemOut):
    pass


class BankingOpeningBalance(BankingOpeningBalanceItem):
    pass


class ObjectWithRawData(BaseModel, Generic[VarModel]):
    chift_data: VarModel
    raw_data: dict
