# Wrenfold Loans

Back-end service for the Wrenfold Libraries lending desks: members borrow items, return them and renew them.

## Rules

- A loan lasts 21 days (`LOAN_PERIOD_DAYS`). Twenty-one days keeps popular titles circulating between branches
  while giving members three weekends to finish a book; the circulation board set it in 2023.

## Layout

| Path | What it holds |
|---|---|
| `loans/` | the HTTP API, the loan service and its storage |
| `config/` | runtime settings (values come from the environment) |
| `sql/` | the database schema |
| `scripts/` | deployment helpers |

## Running

```
pip install -e .
uvicorn loans.app:app --port 8080
```
