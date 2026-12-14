**CloudVault** is a full-stack cloud computing project built with **Python Flask**, **SQLite**, **Werkzeug**, **Boto3**, and a responsive **light-theme SaaS frontend**. It supports two configurable storage backends via environment variables:

1. **Local Filesystem Storage (`local`)** — default offline mode storing objects in `uploads/`.
2. **LocalStack S3-Compatible Object Storage (`s3`)** — local AWS simulation running inside **Docker**, accessed through **Boto3** using dummy credentials (`test`/`test`) without requiring a real AWS account or incurring charges.

Both modes share the same SQLite metadata database (`database/cloudvault.db`), enforce per-user authentication, authorization, CSRF protection, storage quotas, and controlled time-limited sharing, and preserve existing files even when switching storage modes.

---

## Problem Statement

Users need a secure, multi-tenant web application to store, organize, search, and selectively share files without overwriting collisions or exposing private files via predictable URLs. At the same time, learning cloud storage engineering requires hands-on experience with S3 object storage APIs, buckets, object keys, Boto3, and pre-signed URLs—without needing paid cloud accounts. CloudVault solves both needs by providing a clean local storage system paired with an interchangeable LocalStack S3-compatible backend.

---

## Service Classification: Implemented vs. Emulated vs. Future AWS

| Layer | Implemented Locally (Active) | Locally Emulated (Docker / LocalStack) | Proposed Future Real AWS Integration |
| :--- | :--- | :--- | :--- |
| **Web Application** | Python Flask (`app.py`) on `127.0.0.1:5050` | — | **Amazon EC2** (with Gunicorn + Nginx) |
| **Object Storage** | `LocalStorageBackend` (`uploads/`) | **LocalStack S3** (`S3StorageBackend` + Boto3 at `127.0.0.1:4566`) | **Amazon S3** (managed bucket with SSE encryption) |
| **Metadata Database** | SQLite (`database/cloudvault.db`) | — | **Amazon RDS** (PostgreSQL / MySQL) |
| **Access Control** | Flask sessions, Werkzeug hashes, CSRF, `user_id` checks | Dummy LocalStack credentials (`test`/`test`) | **AWS IAM** Roles & least-privilege policies |

---

## System Architecture & Data Flow

```text
+------------------------------------------------------------------------+
|                        Browser (Light-Theme SaaS UI)                   |
|   Login / Register  |  Dashboard  |  File Manager  |  Profile  | Share |
+------------------------------------+-----------------------------------+
                                     | HTTP + Session Cookie + CSRF Token
                                     v
+------------------------------------------------------------------------+
|                     Flask Backend (app.py + security.py)               |
|   - Auth & Ownership Checks (user_id == g.user.id)                     |
|   - Quota Calculation & Validation (16 MB/file, 100 MB/user default)   |
|   - Selects Active Backend via CLOUDVAULT_STORAGE_BACKEND              |
+------------------+-----------------------------------+-----------------+
                   |                                   |
                   v                                   v
+----------------------------------+  +----------------------------------+
|   Metadata Layer (db.py)         |  | Storage Layer (storage.py)       |
|   SQLite: database/cloudvault.db |  | StorageBackend (ABC)             |
|   - users, folders, share_links  |  |  |-- LocalStorageBackend         |
|   - files (records               |  |  |   -> uploads/user_<id>/<uuid>  |
|     storage_backend & bucket)    |  |  |-- S3StorageBackend (Boto3)    |
+----------------------------------+  |      -> LocalStack S3 (Docker)   |
                                      |         http://127.0.0.1:4566    |
                                      |         Bucket: cloudvault-files |
                                      +----------------------------------+
```

### Upload & Download Data Flow
1. **Upload:** Browser sends `multipart/form-data` with CSRF token -> Flask validates session, extension allowlist, size limit, and storage quota -> generates a collision-free object key (`user_<id>/<uuid>.<ext>`) -> writes bytes to either `uploads/` (`local`) or LocalStack S3 via `s3.put_object()` (`s3`) -> records metadata (`storage_backend`, `storage_bucket`, `stored_filename`, `file_size`) in SQLite.
2. **Download / Pre-Signed URL:** Browser requests `/files/<id>/download` or `/files/<id>/presign` -> Flask verifies login and ownership (`record.user_id == g.user.id`) -> routes to the backend recorded on that file (so files uploaded in `local` mode still work in `s3` mode and vice versa). In `s3` mode, `/files/<id>/presign` generates a time-limited AWS SigV4 pre-signed URL (`ExpiresIn=300` seconds) via `boto3.generate_presigned_url()`.
3. **Controlled Sharing:** Owner generates a secret token stored in `share_links` with an `expires_at` UTC timestamp -> recipient accesses `/s/<token>` -> Flask verifies token existence and expiration before streaming or issuing a short-lived pre-signed redirect (`?presigned=1`).

---

## Core Cloud & AWS Concepts Explained

- **Amazon Web Services (AWS):** On-demand cloud computing platform providing compute, storage, database, and identity services.
- **Object Storage & Amazon S3:** Object storage manages data as discrete objects (binary payload + metadata + unique key) inside flat namespaces called **buckets**, rather than hierarchical OS folders. **Amazon S3 (Simple Storage Service)** is AWS's scalable object store.
- **Buckets & Objects:** A **bucket** (`cloudvault-files`) is the top-level container; an **object** (`user_1/9f2a...pdf`) is each stored file identified by a unique key.
- **Boto3:** The official AWS SDK for Python used by `S3StorageBackend` to run `head_bucket`, `create_bucket`, `put_object`, `get_object`, `head_object`, `delete_object`, and `generate_presigned_url`.
- **Docker & LocalStack:** **Docker** packages services into isolated containers. **LocalStack** runs inside Docker (`docker-compose.yml`) to emulate AWS APIs such as S3 locally on `http://127.0.0.1:4566` using dummy credentials (`test`/`test`).
- **Pre-Signed URLs:** Time-limited cryptographic URLs signed with SigV4 (`X-Amz-Signature`) that grant temporary download access to a specific S3 object without making the bucket public. CloudVault generates them *only after* verifying user ownership or share-link validity.
- **LocalStack vs. Actual AWS:** LocalStack simulates S3 APIs on one local Docker container for zero-cost development and testing; actual AWS S3 provides multi-AZ durability, global replication, KMS encryption, and production IAM enforcement.

---

## Database Schema

`database/cloudvault.db` is initialized and migrated automatically at startup:
- **`users`**: `id`, `name`, `email` (UNIQUE), `password_hash`, `created_at`
- **`folders`**: `id`, `user_id` (FK), `name`, `created_at`
- **`files`**: `id`, `user_id` (FK), `folder_id` (FK), `original_filename`, `stored_filename` (UNIQUE), `file_size`, `file_type`, `mime_type`, `storage_backend` (`local` or `s3`), `storage_bucket`, `uploaded_at`
- **`share_links`**: `id`, `file_id` (FK), `user_id` (FK), `token` (UNIQUE), `expires_at`, `created_at`, `download_count`

---

## Installation & Execution on macOS

### Option A: Local Filesystem Mo
- **Switching modes:** Files uploaded in `local` mode retain `storage_backend='local'` in SQLite and remain downloadable even after switching `CLOUDVAULT_STORAGE
