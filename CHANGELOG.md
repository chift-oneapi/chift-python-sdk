# Changelog

## 0.7.9 - 2026-12-30
- accounting: `InvoicePayment.create` returns the payments created (`items`, each with `invoice_id`, `payment_id` and `matching_number`) instead of `True`. `payment_id` is empty when the payment was recorded but the accounting system did not return its id: do not send it again. Breaking change for callers comparing the result to `True`
- accounting: add `InvoicePayment.delete(invoice_id, payment_id)`, which removes a payment from an invoice

## 0.7.8 - 2026-12-29
- accounting: add `Entry.get`, which reads a single journal entry by its id

## 0.7.7 - 2026-12-29
- invoicing: add `start_date` and `end_date` on invoice lines, the first and last day (included) of the period the line covers, e.g. a subscription's billing period. Empty when the line covers no period
- accounting: `tax_code` on journal entry lines is deprecated, use `tax_info.tax_code` instead and do not send both

## 0.7.6 - 2026-12-28
- pms: add `invoice_type` (`customer_invoice` / `customer_refund`), `status` (`issued` / `pending`), `credited_invoice_id` (the invoice a refund credits), `pdf` (base64), `currency`, `currency_exchange_rate` and `due_date` on invoices
- pms: add `transactions` on invoices, the accounting transactions an invoice lists
- pms: add `invoice_ids`, `payment_method_id`, `taxed_transaction_id` and `stay_in_progress` on accounting transactions
- accounting: add `analytic_distribution` on financial entry lines
- pos: `total_orders` is optional on report orders, not every POS gives it

## 0.7.5 - 2026-12-25
- pos/pms: add `DISCOUNT` to `DiscountType`, so order and invoice lines with a discount of this type parse

## 0.7.4 - 2026-12-24
- pos: add `employee_id` and `employee_name` on order lines, the employee (e.g. the waiter) who served the line when the POS gives one

## 0.7.3 - 2026-12-24
- pos: add `sku` on products, the stock keeping unit set in the POS when it gives one

## 0.7.2 - 2026-12-20
- syncs: mapping and sub-mapping `conditions` accept boolean values, so syncs using `keepIfFilled` parse again (`Sync.get`, `Sync.all`)

## 0.7.1 - 2026-12-19
- pos: add `currency` on locations and closures, the ISO 4217 code of the location's or closure's currency when the POS gives one
- pms: add `currency` on locations
- pos: closure operation `type` is now the `ClosureOperationType` enum (`withdrawal`, `exceptional_withdrawal`, `deposit`, `adjustment`) instead of a free string. Breaking change for callers comparing it to a string: compare to `ClosureOperationType.withdrawal` or to `.value`
- invoicing: add `credited_invoice_id` on invoices, the invoice a credit note credits
- accounting: add `regulatory_transmissions` on journals (e.g. Veri*Factu)
- openapi: `Type` stays the cube enum (`cube`, `view`); the new inline enums are named `JournalRegulatoryTransmissionType` and `ObjectFieldType`
- syncs: regenerate the models of the consumer sync objects, issues, mappings and execution logs/transactions endpoints (`SyncIssue`, `ObjectItem`, `ObjectKindItem` and new action/issue models)

## 0.7.0 - 2026-12-07
- security: require patched versions of the HTTP stack: `requests>=2.34.0`, `urllib3>=2.8.0`, `certifi>=2026.10.18`, `idna>=3.15` (fixes CVE-2026-144304 in certifi and the high urllib3 CVEs, including CVE-2025-66418, CVE-2025-66471, CVE-2026-21441, CVE-2026-97687 and CVE-2026-97689). Projects pinning older versions of these packages will get a resolver conflict when upgrading
- Python 3.9 is no longer supported, the SDK now requires Python 3.10+ (urllib3 2.8.0 dropped 3.9, which is end-of-life). Breaking change for callers still on 3.9
- examples: `examples/sample.py` reads its credentials from `CHIFT_CLIENT_SECRET`, `CHIFT_CLIENT_ID` and `CHIFT_ACCOUNT_ID`

## 0.6.25 - 2026-12-06
- pos: add the `location_id` filter on payments (`consumer.pos.Payment.all(params={"location_id": ...})`)
- payment: transaction `amount` is signed from the balance's side (money going out is negative) and includes the fee; `fee` is positive when charged, so the balance moves by `amount - fee`
- payment: `internal_move_out` and `internal_move_in` are removed, `internal_move` is back and no longer deprecated: the sign of the amount gives the direction. Breaking change for callers using the two values added in 0.6.22
- accounting: add `ledger_account` on payment methods
- commerce: add `return_id` on order refunds
- consumers: add `AccessLink` (`consumer.AccessLink.create(...)`, `consumer.AccessLink.delete(id)`) to create and revoke stable links to the consumer's page
- consumers: add `EmailReminder` (`consumer.EmailReminder.create(...)`) to send the consumer the reminder email to complete a sync or activate its connection
- syncs: the consumer sync link accepts `step`, `redirect`, `language` and `stepper`; journeys gain a `questions` step
- the Communication vertical is removed from the `Api` enum

## 0.6.24 - 2026-12-03
- invoicing: add `shipping_country` on invoices, the ISO 3166-1 country of the delivery address

## 0.6.23 - 2026-11-26
- pagination: `all()` and `iter_all()` follow cursor pages on the endpoints that have them, so each page resumes where the last one stopped instead of making the API read every page before it again. An endpoint without cursor pages, or a cursor that expired between two pages, goes on by page number

## 0.6.22 - 2026-11-17
- payment: add the `internal_move_out` and `internal_move_in` transaction accounting categories. `internal_move` is deprecated: the API no longer returns it, and filtering on it returns `internal_move_in`

## 0.6.21 - 2026-11-13
- spend: add the `employee_expense` payable type and `expense_category_id` on payable lines
- spend: add `ExpenseCategory` (`/spend_management/expense-categories`: list, create, update)

## 0.6.20 - 2026-11-11
- accounting: add `ExpenseCategory` (`GET /accounting/expense-categories`) to list the expense categories whose `id` goes into `category_id` on expense lines

## 0.6.19 - 2026-11-10
- accounting: expense lines (`ExpenseLineItem`) use `category_id` instead of `account_number` and accept `analytic_distribution`. Breaking change for callers sending `account_number`: it is no longer accepted, send `category_id` instead

## 0.6.18 - 2026-10-27
- pos: add `prepayment_method_id` to order lines (`POSItem`). Set when the line is a prepayment movement (gift card or package sold or used) rather than revenue; it references the payment method that settles the prepayment

## 0.6.17 - 2026-10-19
- verticals: add "spend" vertical with endpoints for spend management

## 0.6.16 - 2026-10-08
- pagination: add `page_size` to `all()` and `iter_all()` to set how many items each request asks for (default stays 100). `limit` still wins when it is smaller

## 0.6.15 - 2026-10-02
- connections: add `datalayer` to `ConnectionItem` (new `DatalayerInfo` model: `status`, `last_sync_date`). `status` is one of `ready`, `stale`, `syncing`, `not_enabled`

## 0.6.14 - 2026-09-28
- client: normalize boolean params

## 0.6.13 - 2026-09-23
- pos: add `location_id` query parameter to get tax rates

## 0.6.12 - 2026-09-09
- pos/pms: add cash register movements on closures — new `ClosureOperationItem` model (`type`, `total`) and `POSClosureInformationItem.operations`.

## 0.6.11 - 2026-08-20
- fix: the pieces of a request path that change per call (`extra_path`, `chift_model`) are now passed as arguments instead.

## 0.6.10 - 2026-07-24
- datalayer: add `fiscal_years_back`, `full_history`, and `entity_filter` options to `DatalayerEnableBody` for finer control over sync scope
- accounting: add `active` field to `FolderItem` to indicate whether a folder is active in the target software (separate from `selected`)
- accounting: add `due_dates` to `OutstandingItem` (new `OutstandingItemDueDatesOut` model: `due_date`, `payment_method`, `payment_method_id`, `amount`)
- pos/pms: add modifiers support — new `ModifierLine`, `ModifierOptionItem`, `ModifiersItem` models; `PMSOrderLineItem.modifiers` and `POSItem.modifiers` added
- pos: add `modifier_groups_ids` to `POSProductItem`
- pos: add `order_id` to `POSPaymentItem`
- pos: add `invoice_id` to `POSOrderItem`
- syncs: add `manual_mapping` field to sync field mapping input/output
- syncs: `ReadSyncItem`/`CreateSyncItem.config` changed from the typed `SyncConfig` model to a generic object (`SyncConfig` model removed)
- analytics: add public Cube query API models (`CubeLoadQuery`, `CubeLeafFilter`/`CubeAndFilter`/`CubeOrFilter`, `CubeOrderItem`, `CubeTimeDimension`, `QueryResponse`, `PublicCubeMetaCube`, `PublicCubeMetaMember`, `PublicCubeRelationship`)

## 0.6.9 - 2026-07-20
- banking: add get opening balance endpoint (`consumer.banking.OpeningBalance`)
- banking: rename `open_balance` to `opening_balance` in `BankingTransactionItem` model

## 0.6.8 - 2026-07-15
- fix: `Consumer.create()` (and other classmethod managers) no longer raise `AttributeError: 'Consumer' has no attribute 'chift_model_create'`; `CreateMixin.create` resolves the create path with a fallback to `chift_model`

## 0.6.7 - 2026-07-10
- client: add `datalayer` parameter on request methods to send the `x-chift-datalayer` header. Supports both modes: `datalayer=True` (`"true"`) and `datalayer="if_available"`

## 0.6.6 - 2026-06-30
- pms: add optional `is_company` field to the `PMSCustomerItem` model

## 0.6.5 - 2026-06-25
- pms: add invoice_ref field on payments

## 0.6.4 - 2026-06-02
- accounting: batch endpoint

## 0.6.3 - 2026-05-29
- update to the models (payment, invoicing)

## 0.6.2 - 2026-05-20
- add description to Transaction model 

## 0.6.1 - 2026-05-15
- payments: add payout endpoint
- banking: add custom endpoint

## 0.6.0 - 2026-05-08
- models: allow extra fields

## 0.5.18 - 2026-05-07
- accounting: add pdf_name and name in different models to support specifying a name for a pdf

## 0.5.17 - 2026-05-06
- pos: add `Tax` model and `get tax rates` endpoint (`/pos/tax-rates`)

## 0.5.16 - 2026-14-26
- banking: add new values `cashback` and `interest` in `OperationType` Enum
- banking: add new fields `bank_account_id` and `open_balance` in `BankingTransactionItem` model
- commerce: add new field `vat` in `CommerceAddressItemOut` model

## 0.5.15 - 2026-03-26
- accounting: add iter-all to `invoice` model

## 0.5.14 - 2026-03-25
- commerce: add new field `taxable` in `ProductVariantItem`, `VariantItem` models
- sync: add new models `ChiftPageSyncExecutionItem`, `SyncExecutionItem`
- sync: add new field `parentexecutionid` in `ChainExecutionItem` model

## 0.5.13 - 2026-03-13
- pms: add transactions model

## 0.5.12 - 2026-03-13
- Fix exception raising when response status is 401

## 0.5.11 - 2026-03-13
- add create/update/delete endpoints in the Invoicing API

## 0.5.10 - 2026-03-09
- update create bank transaction data model
- add "Get bookyears" for accounting

## 0.5.9 - 2026-02-18
- syncs: add skip_mappings field to sync configuration

## 0.5.8 - 2026-02-18
- models: rename duplicate models

## 0.5.7 - 2026-02-17
- update pos model

## 0.5.5 - 2026-01-30
- mixins: reapply client state between calls to get_all

## 0.5.4 - 2026-01-19
- ecommerce: revert make quantity float

## 0.5.3 - 2026-01-19
- consumer: update redirect url length

## 0.5.2 - 2026-01-19
- ecommerce: make quantity float

## 0.5.1 - 2025-12-20
- accounting: update models (new attributes)

## 0.5.0 - 2025-12-12
- client: accept gzip compressed responses

## 0.4.2 - 2025-12-05
- sync: add mapping hidden_source_ids field

## 0.4.1 - 2025-11-04
- accounting: add bank related endpoints

## 0.4.0 - 2025-10-30
- banking: add banking vertical with bank accounts and bank transactions endpoints

## 0.3.29 - 2025-10-30
- accounting: add folder models and endpoints

## 0.3.28 - 2025-10-22
- invoicing: adapt analytic distribution in invoices retrieval model

## 0.3.27 - 2025-10-22
- invoicing: add analytic distribution in invoices retrieval model

## 0.3.26 - 2025-10-21
- accounting: add automated_matching_number field on financial entries + accounting payments and payment methods

## 0.3.25 - 2025-10-12
- revert AwareDatetime to datetime

## 0.3.24 - 2025-10-11
- invoicing: add document_type for attribute to upload document endpoint

## 0.3.23 - 2025-10-08
- pos: update closure item (add tip)

## 0.3.22 - 2025-10-03
- accounting: add journal entry with multiple analytic plans retrieval (iter_all)

## 0.3.21 - 2025-10-03
- accounting: add journal entry with multiple analytic plans retrieval

## 0.3.20 - 2025-10-01
- accounting: adapt output model of expenses

## 0.3.19 - 2025-09-28
- accounting: add expense model and endpoint

## 0.3.18 - 2025-09-12
- invoicing: add analytical accounting information to invoices

## 0.3.17 - 2025-09-12
- sync: add more sync configuration options

## 0.3.16 - 2025-09-12
- sync: add presync info

## 0.3.15 - 2025-09-11

- invoicing: add bank account and bank transactions routes

## 0.3.14 - 2025-09-10

- chore: update openapi documentation

## 0.3.13 - 2025-08-25

- accounting: revert MultipleEntryMatching changes, fix Payment model methods

## 0.3.12 - 2025-08-21

- accounting: enhance MultiPlan Accounts with create, get, and update methods
- accounting: add Payment model and enhance Journal and MultipleEntryMatching classes with create methods
- accounting: add comprehensive tests for AnalyticAccountMultiPlan including create, update, and retrieval functionalities
- refactor: remove unused map_model parameters from AnalyticAccountMultiPlan methods for cleaner code

## 0.3.11 - 2025-08-13
* accounting: add get balances of account

## 0.3.10 - 2025-08-08

* accounting: add custom route
* pms: add description field to payments

## 0.3.9 - 2025-07-29

* accounting: add payment method indication in due dates

## 0.3.8 - 2025-07-29

* add object to handle invoices with multiple analytic plans

## 0.3.7 - 2025-07-29

* add due_dates field on Invoices and Journal Entries

## 0.3.6 - 2025-07-25

* add comprehensive field descriptions across all models
* add new models: `FECItemOut`, `ExtendedIssueItem`, `IssueEvent`, `ChiftPageObjectivesItem`, `FolderAddressItem`
* update `BankAccount` models: make IBAN optional, add account_number field
* add date field to `ObjectivesItem`
* fix default values for POS/PMS order fields (discount, refund, tip, delivery_fee)
* add last_updated_on and sku fields to `ProductItemOutput`
* add last_payment_date to `InvoiceItemOut` models
* add other_currencies_allowed field to `Journal` model
* improve field validation and constraints

## 0.3.5 - 2025-07-23
* add 'service' type as line item type for POS

## 0.3.4 - 2025-07-22
* add the internal x-chift-extra-context header

## 0.3.3 - 2025-06-25
* update of the `total` field renamed to `amount` for the payment endpoint

## 0.3.2 - 2025-07-02
* reset client_request_id and raw_data after a request

## 0.3.1 - 2025-06-22
* make sure pagination stops if list of items is empty

## 0.3.0 - 2025-06-18
* add possibility to iterate over pages when doing all requests instead of loading everything in memory
* improve typing on mixins concerning map_model and raw_data parameters
* update models (add create journal, create bank account, create ledger account)

## 0.2.0 - 2025-06-09
* remove raw-data and x-chift-client-requestid from headers on uncessary endpoints

## 0.1.99 - 2025-06-09
* allow to use x-chift-client-requestid header for Idempotency on create/update requests

## 0.1.98 - 2025-05-27
* allow to use raw_data parameter to get raw data from the API

## 0.1.97 - 2025-05-21
* add IssueLevel enum with "error" and "warning" values
* add "general_discount" option to POSLineItemType
* add `cost` field to ProductItemInput
* add `level` field to IssueItem model
* add `iban` field to Journal model
* fix multiple typos (sofware → software)
* update field types and descriptions
* change `account_number` in PMSCustomerItem from required to optional
* improve documentation for `account_info` and partner_info fields

## 0.1.96 - 2025-04-28
* fix models

## 0.1.95 - 2025-04-22
* migrate from pydantic.v1 BaseModel to pydantic.BaseModel
* added unit tests

## 0.1.94 - 2025-04-22
* update OpenAPI documentation

## 0.1.93 - 2025-04-19
* update `InvoicingPaymentItem` with optional fields: `payment_method_id`, `payment_method_name`, `invoice_id`, `invoice_number`

## 0.1.92 - 2025-04-18
* changed fields to optional `account_number`, `journal_id`, `journal_name`
* updated `integrationid` data type from `str` to `int`

## 0.1.91 - 2025-04-17
* fix float field in models

## 0.1.90 - 2025-04-16
* migrate to Pydantic 2.0

## 0.1.89 - 2025-04-15
* add route get taxes (PMS)

## 0.1.88 - 2025-04-01
* internal: add ignored error codes

## 0.1.87 - 2025-03-31
* ecommerce: add unit_cost to product variant

## 0.1.86 - 2025-03-20
* pos: improve closure model

## 0.1.85 - 2025-02-25
* accounting: add push attachment endpoint

## 0.1.84 - 2025-02-18
* pms: add get one customer endpoint

## 0.1.83 - 2025-02-10
* add support for specific header

## 0.1.82 - 2025-01-20
* invoicing: add italian specific fields

## 0.1.81 - 2025-01-13
* fix vat code models

## 0.1.80 - 2025-01-11
* invoicing: return exchange rate on invoices

## 0.1.79 - 2024-12-23
* accounting: add multiple matching endpoint

## 0.1.78 - 2024-12-20
* invoicing: fix invoicing router error

## 0.1.77 - 2024-12-20
* invoicing: add payments and payment methods

## 0.1.76 - 2024-12-10
* pos: add discount type

## 0.1.75 - 2024-12-01
* invoicing: add Italian specificities regarding e-Invoicing

## 0.1.74 - 2024-11-19
* pms: add customers route

## 0.1.73 - 2024-11-12
* pms: update model and add new route

## 0.1.72 - 2024-10-21
* sync: add update mixin for sync configuration modification

## 0.1.71 - 2024-10-01
* ecommerce: add tags on orders
* accounting: add account info when creation is required in the entry creation request

## 0.1.70 - 2024-10-01
* pos: add product type & menu_id

## 0.1.69 - 2024-09-22
* invoicing: add accounting date on invoices

## 0.1.68 - 2024-08-26
* payment: add endpoint for payment retrieval

## 0.1.67 - 2024-08-19
* accounting: add endpoint to match accounting entries
* custom: fix delete mixin
* ecommerce: add removed tag on fees

## 0.1.66 - 2024-08-17
* ecommerce: add returns on orders and current amounts

## 0.1.65 - 2024-08-02
* invoicing: add externa_reference on contacts

## 0.1.64 - 2024-07-09
* support test client

## 0.1.63 - 2024-06-30
* new field delivery_fee in POS model

## 0.1.62 - 2024-06-10
* connections: add delete endpoint

## 0.1.61 - 2024-05-31
* get integration: add post_connections

## 0.1.60 - 2024-05-26
* ecommerce: add creation date on transactions

## 0.1.59 - 2024-05-23
* POS: add new field 'guests'

## 0.1.58 - 2024-05-22
* pms: add PMS vertical

## 0.1.57 - 2024-05-22
* ecommerce: add transactions on refunds + new order status

## 0.1.56 - 2024-05-07
* ecommerce: add delivery date on orders

## 0.1.55 - 2024-04-11
* ecommerce: add product categories on order line items

## 0.1.54 - 2024-04-11
* ecommerce: add id on shipping refunds

## 0.1.53 - 2024-04-10
* ecommerce: add id on fees

## 0.1.52 - 2024-04-03
* fix issues connection creation

## 0.1.50 - 2024-04-03
* add endpoints to create connections and consumers

## 0.1.49 - 2024-03-26
* add countries endpoint in eCommerce

## 0.1.48 - 2024-03-13
* update connection model: add agent field

## 0.1.47 - 2024-03-13
* add challenge question in sync mapping model

## 0.1.46 - 2024-02-27
* add analytic accounts support in SDK (Accounting)

## 0.1.45 - 2024-02-26
* update POS model: description optional

## 0.1.44 - 2024-02-25
* update orders model (eCommerce): add discounts on fees

## 0.1.43 - 2024-02-17
* update models to support custom mappings

## 0.1.42 - 2024-02-16
* update orders model (eCommerce): multiple payment methods + transactions + creation date on each element of an order

## 0.1.41 - 2024-02-14
* update journal entries creation (Accounting): add possibility to create draft entries

## 0.1.40 - 2024-02-06
* update orders model (eCommerce): add gift card detail

## 0.1.39 - 2024-01-31
* update refunds model (eCommerce): add shipping details

## 0.1.38 - 2024-01-28
* update refunds model (eCommerce)

## 0.1.37 - 2024-01-25
* update accounting category model (POS)

## 0.1.36 - 2024-01-25
* add new POS route: Get accounting categories

## 0.1.34 & 0.1.35 - 2024-01-21
* fix delete requests response handling

## 0.1.33 - 2024-01-20
* new endpoint to delete datastoredata by id

## 0.1.32 - 2024-01-12
* update invoicing API: add custom get and update endpoints

## 0.1.31 - 2024-01-04
* update sync models due to update in mappings

## 0.1.30 - 2023-12-29
* update models + add endpoint: add categories and taxes to eCommerce

## 0.1.29 - 2023-12-19
* update models + add endpoint: add payment methods to eCommerce

## 0.1.28 - 2023-12-06
* update models: description of mappings is optional + multiple triggers on flows

## 0.1.27 - 2023-12-05
* fix custom API get one

## 0.1.26 - 2023-11-24
* New routes for POS: Get products & Get product categories

## 0.1.25 - 2023-11-16
* update models: add special AddressType for Invoicing API

## 0.1.24 - 2023-11-13
* update models: add cost and available_quantity on products in invoicing API

## 0.1.23 - 2023-11-07
* fix accounting/invoices params

## 0.1.22 - 2023-11-05
* add delete endpoint on custome API

## 0.1.21 - 2023-11-01
* add optional params on create and update endpoint

## 0.1.20 - 2023-10-12
* update models to have metadata

## 0.1.19 - 2023-10-12
* Retry: retry mechanism on 502 if 'max_retries' is passed to ChiftClient

## 0.1.18 - 2023-10-09
* Payment: add balances endpoints

## 0.1.17 - 2023-10-09
* Accounting: generic endpoint for entries creation

## 0.1.16 - 2023-10-05
* Errors: missing detail in error

## 0.1.15 - 2023-09-22
* Accounting: add outstandings, financial-entry endpoints

## 0.1.14 - 2023-09-22
* Invoicing: add support for custom endpoints

## 0.1.13 - 2023-09-19
* Invoicing: use model with pdf

## 0.1.12 - 2023-09-11
* Payment: add new types

## 0.1.11 - 2023-09-11
* Fixes + CI improvments

## 0.1.10 - 2023-09-08
* Fixes + models update

## 0.1.9 - 2023-08-29
* Payment: add new vertical

## 0.1.8 - 2023-08-22
* Sync,Data,Connection,Log direcly accessible from consumer

## 0.1.7 - 2023-08-18
* Ecommerce: add variants

## 0.1.6 - 2023-08-17
* Custom: support for custom endpoint added

## 0.1.5 - 2023-08-17
* models: bugfixes (optional id)

## 0.1.4 - 2023-08-16
* models: update (datastore)

## 0.1.3 - 2023-08-16
* Mixin: update

## 0.1.1 - 2023-08-01
* Accounting: add journal entries

## 0.1.0 - 2023-08-01
* First release
