# Software Requirements Specification (SRS) - SentinelStream

## 1. Project Overview
SentinelStream is a real-time fraud detection engine designed for high-speed financial transactions.

## 2. Functional Requirements
* **FR1: Secure Transaction Logging**: Every incoming transaction must be stored in an immutable PostgreSQL ledger with an idempotency check.
* **FR2: User Transaction History API**: An endpoint to retrieve all past transactions for a specific `user_id`.
* **FR3: Current Balance Check**: A real-time calculation of a user's total available funds based on ledger history.

## 3. Technical Constraints
* **Latency**: All API responses must be under 200ms.
* **Database**: PostgreSQL (3NF Normalization).
* **Documentation**: Automated Swagger/OpenAPI documentation.