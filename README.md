# ☁️ CloudVault — Secure Cloud File Storage System

CloudVault is a full-stack cloud computing application designed for secure file storage, management and sharing. It integrates Python Flask, SQLite and S3-compatible object storage to demonstrate practical cloud computing concepts through a secure and modular web application.

The application supports both local filesystem storage and AWS S3 emulation using LocalStack, without requiring a paid AWS account.

---

## 🛑 Problem Statement

Traditional file storage systems face several challenges:

- Unauthorized access to private files.
- Difficulty in organizing and managing digital files.
- Lack of controlled and secure file-sharing mechanisms.
- Inefficient storage resource management.
- Cloud infrastructure costs during development and testing.

---

## 💡 The Solution

CloudVault provides a centralized file management platform that combines secure authentication, flexible storage management and cloud service integration.

The application supports two interchangeable storage modes:

- **Local Filesystem Storage:** Stores files directly on the local machine.
- **S3-Compatible Object Storage:** Uses LocalStack and Boto3 to simulate Amazon S3 operations.

Both storage modes share a common metadata database and application-level security mechanisms.

---

## 🚀 Core Features

- Secure user registration and authentication.
- Personalized file management dashboard.
- File upload, download, search and deletion.
- Folder-based file organization.
- User-specific storage quotas and usage monitoring.
- Time-limited file-sharing links.
- Unique storage keys to prevent filename collisions.
- Configurable local and S3-compatible storage backends.
- Pre-signed URLs for temporary object access.
- Responsive and user-friendly interface.

---

## 🛠️ Tech Stack

### 💻 Frontend

- HTML5
- CSS3
- JavaScript
- Responsive SaaS dashboard

### ⚙️ Backend

- Python
- Flask
- Werkzeug
- Flask Sessions

### 🗄️ Database

- SQLite
- SQL queries for metadata management
- User, file, folder and sharing records

### ☁️ Cloud & Storage

- Amazon S3-compatible APIs
- LocalStack
- Boto3
- Local Filesystem Storage

### 🐳 Development & Testing

- Docker
- Docker Compose
- Pytest
- Git and GitHub

---

## 🏗️ System Architecture

```text
                    Client Browser
                          |
                  Flask Application
                          |
            Authentication & Security
                          |
                  Application Logic
                    /           \
                   /             \
          SQLite Database     Storage Layer
                                /       \
                               /         \
                     Local Storage    Boto3 SDK
                                          |
                                    LocalStack S3
                                          |
                                    Storage Bucket
```

The application follows a modular architecture that separates the frontend, business logic, security, database operations and storage implementation.

This separation allows the storage backend to be changed without significantly modifying the core application.

---

## ⚙️ How It Works

### File Upload

1. The user authenticates and selects a file.
2. The application validates the file type, size and available storage quota.
3. A unique storage key is generated.
4. The file is uploaded to the configured storage backend.
5. File metadata is recorded in the SQLite database.

### File Download

1. The user requests a stored file.
2. The application verifies authentication and file ownership.
3. The corresponding storage backend is identified.
4. The file is retrieved directly or accessed through a temporary pre-signed URL.

### File Sharing

1. The file owner generates a sharing link.
2. A unique token and expiration timestamp are created.
3. The recipient accesses the file through the generated link.
4. The application validates the token before granting access.

---

## 🗄️ Database Design

SQLite is used to maintain application metadata independently of physical file storage.

| Table | Description |
|---|---|
| `users` | Stores user information and password hashes |
| `folders` | Maintains user-specific folder information |
| `files` | Stores file metadata, ownership and storage details |
| `share_links` | Maintains sharing tokens and expiration timestamps |

The actual file contents are stored in the configured storage backend rather than directly in the database.

---

## 🔐 Security Implementation

- Password hashing using Werkzeug.
- Session-based user authentication.
- User-specific file ownership verification.
- Cross-Site Request Forgery (CSRF) protection.
- File extension and upload size validation.
- Unique storage keys to prevent filename collisions.
- Parameterized SQL queries.
- Storage quota enforcement.
- Expiring file-sharing tokens.
- Temporary pre-signed download URLs.

---

## 📂 Project Structure

```text
CloudVault1/
│
├── app.py
├── config.py
├── db.py
├── security.py
├── storage.py
│
├── templates/
├── static/
├── tests/
├── docs/
│
├── docker-compose.yml
├── requirements.txt
├── pytest.ini
├── .env.example
├── .gitignore
└── README.md
```

- `app.py` → Main Flask application and request handling.
- `config.py` → Application and storage configuration.
- `db.py` → Database initialization and operations.
- `security.py` → Authentication and security utilities.
- `storage.py` → Local and S3-compatible storage implementations.
- `templates/` → HTML templates.
- `static/` → CSS, JavaScript and frontend assets.
- `tests/` → Automated application tests.
- `docs/` → Project documentation.
- `docker-compose.yml` → LocalStack container configuration.

---

## 🛠️ Installation & Local Deployment

### Prerequisites

- Python 3
- pip
- Git
- Docker Desktop (for S3-compatible storage)

### 1. Clone the Repository

```bash
git clone https://github.com/BuiltWithChetna/CloudVault1.git
cd CloudVault1
```

### 2. Set Up the Environment

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

### 3. Run with Local Storage

```bash
export CLOUDVAULT_STORAGE_BACKEND=local
python3 app.py
```

### 4. Run with S3-Compatible Storage

Start Docker Desktop and execute:

```bash
docker compose up -d
export CLOUDVAULT_STORAGE_BACKEND=s3
python3 app.py
```

**LocalStack Endpoint:** `http://127.0.0.1:4566`

### 5. Access the Application

Open your browser and navigate to:

[http://127.0.0.1:5050](http://127.0.0.1:5050)

### 6. Run Automated Tests

```bash
python -m pytest -v
```

*Setup instructions describe the local prototype. Source files are being reviewed and published incrementally.*

---

## 🌐 Future Improvements

- ☁️ Production deployment using Amazon EC2.
- 🗄️ Integration with Amazon RDS and Amazon S3.
- 🔑 AWS IAM-based access management.
- 🔐 Multi-factor authentication and file encryption.
- 📂 File versioning and recovery.
- 📊 Advanced storage analytics.
- 🔄 Automated backup and disaster recovery.
- 🚀 CI/CD pipeline integration.

---

## 📌 Why This Project?

CloudVault was developed to explore practical software engineering and cloud computing concepts, including:

- Backend application development.
- Database design and integration.
- Secure authentication and authorization.
- Object storage and cloud architecture.
- AWS SDK integration.
- Docker-based service deployment.
- Modular and maintainable software design.

The project is undergoing hands-on development, testing and technical review based on an initial AI-assisted prototype.

---

## 👩‍💻 Authors

- [Chetana Phalke](https://github.com/BuiltWithChetna)
- [Gauri Mundada](https://github.com/gourimundada3-stack)
