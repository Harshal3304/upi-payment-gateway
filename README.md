# Enterprise UPI Payment Gateway & Ledger API

A production-grade, RESTful Fintech API simulating a payment aggregator (like Razorpay/Stripe). Built to process peer-to-merchant (P2M) UPI transactions, generate dynamic QR codes, and maintain an immutable financial ledger.

## 🚀 Key Features

- **Dynamic UPI QR Generation:** Generates scan-to-pay QR codes adhering strictly to NPCI string formats (`upi://pay?pa=...`).
- **Omni-Channel Ledger:** Maintains strict database normalization for tracking payments, refunds, and merchant relationships using SQLAlchemy Foreign Keys.
- **Identity & Access Management (IAM):** Secures endpoints via API Key authentication injected via FastAPI dependency sub-routines.
- **Asynchronous Webhook Processing:** Dedicated endpoints to catch mock bank callbacks and auto-reconcile database states (PENDING -> SUCCESS).
- **Defensive Pydantic Validation:** Strict payload validation to prevent malformed financial data from hitting the database layer.

## 🛠️ Tech Stack

- **Framework:** FastAPI (Python)
- **Database:** SQLite (dev) with SQLAlchemy ORM
- **Data Validation:** Pydantic
- **Cryptography/Security:** Python `secrets`, API Header Validation
- **Libraries:** `qrcode`, `Pillow`

## 📂 Architecture

The application follows a modular, scalable router-based architecture:

```text
├── database.py          # SQLAlchemy engine & session management
├── models.py            # Relational database tables (Payments, Merchants, Refunds)
├── schemas.py           # Pydantic data validation classes
├── main.py              # Application entry point & dependency injection
└── routers/             # Domain-driven route separation
    ├── merchant.py      # /merchant/register
    ├── payment.py       # /create-payment-intent, /payment/{id}, /generate-qr
    ├── refund.py        # /refund/create
    └── webhook.py       # /webhook/bank, /webhook/refund
```
