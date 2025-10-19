erDiagram
  %% =======================
  %% Simplified OLTP ERD — Payments Domain (with integer cents)
  %% Paste into https://mermaid.live or Markdown with mermaid support
  %% =======================

  CUSTOMER ||--o{ TRANSACTION : "places"
  MERCHANT ||--o{ TRANSACTION : "accepts"
  PAYMENT_METHOD ||--o{ TRANSACTION : "used_for"
  CURRENCY ||--o{ TRANSACTION : "denominated_in"
  TRANSACTION ||--o{ REFUND : "has"
  TRANSACTION ||--o| DISPUTE : "may_have"
  COUNTRY ||--o{ MERCHANT : "located_in"

  %% ----- Entities -----
  CUSTOMER {
    string customer_id PK
    string email
    string status           "active|blocked|deleted"
    datetime created_at
  }

  MERCHANT {
    string merchant_id PK
    string name
    string mcc              "merchant category code"
    string country_code FK  "-> COUNTRY.country_code"
    datetime created_at
  }

  PAYMENT_METHOD {
    string pm_id PK
    string customer_id FK   "-> CUSTOMER.customer_id (nullable)"
    string type             "card|sepa|wallet|..."
    string brand            "visa|mc|amex|..."
    string last4
    string token_ref
    datetime created_at
  }

  CURRENCY {
    string currency_code PK "ISO 4217 (e.g., USD)"
    int decimal_places      "e.g., 2"
    string name
  }

  TRANSACTION {
    string txn_id PK
    string merchant_id FK   "-> MERCHANT.merchant_id"
    string customer_id FK   "-> CUSTOMER.customer_id"
    string pm_id FK         "-> PAYMENT_METHOD.pm_id"
    string currency_code FK "-> CURRENCY.currency_code"
    long amount_cents       "amount stored as integer cents"
    string status           "authorized|captured|refunded|failed"
    datetime created_at
    datetime updated_at
    string idempotency_key
  }

  REFUND {
    string refund_id PK
    string txn_id FK        "-> TRANSACTION.txn_id"
    long amount_cents
    string status           "pending|succeeded|failed"
    datetime created_at
  }

  DISPUTE {
    string dispute_id PK
    string txn_id FK        "-> TRANSACTION.txn_id"
    string reason           "fraud|product_not_received|..."
    string status           "open|won|lost|canceled"
    datetime opened_at
    datetime closed_at
  }

  COUNTRY {
    string country_code PK  "ISO 3166-1 alpha-2"
    string name
  }
