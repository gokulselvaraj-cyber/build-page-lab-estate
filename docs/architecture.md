# Architecture

The lending desk service is a single FastAPI application.

- `loans.api` exposes the checkout, return and member-loan endpoints.
- `loans.service.LoanService` applies the loan rules and calls the repository.
- `loans.repository.LoanRepository` stores loans in the branch database (`sql/schema.sql`).
- `loans.terms.compute_due_date` works out the due date, moving it off Sundays.

Members, titles, items and loans are separate tables; each row carries the ids of the rows it refers to.
