# CloudVault — Secure Cloud File Storage System

A full-stack file storage and management application built using Flask, SQLite and S3-compatible object storage.

## The Problem

Traditional file storage systems often lack centralized access control, secure file sharing and flexible storage management.

## The Solution

CloudVault provides a centralized platform for managing digital files with user-specific access control, storage quotas and secure sharing. Its modular architecture supports both local filesystem storage and AWS S3 emulation through LocalStack.

## Key Features

- User authentication and authorization
- File upload, download, search and deletion
- Folder organization and storage management
- User-specific storage quotas
- Time-limited file sharing
- Password hashing and CSRF protection
- S3-compatible object storage
- Pre-signed download URLs

## Technology Stack

| Component | Technology |
|---|---|
| Frontend | HTML, CSS, JavaScript |
| Backend | Python, Flask |
| Database | SQLite |
| Security | Werkzeug, Flask Sessions |
| Object Storage | LocalStack S3 |
| Cloud SDK | Boto3 |
| Containerization | Docker |
| Testing | Pytest |

## Architecture

```text
Client Browser
      |
Flask Application
      |
Authentication & Access Control
      |
      +-- SQLite Database
      |
      +-- Storage Layer
              |-- Local Filesystem
              |-- LocalStack S3 (Boto3)
```

## Cloud Integration

CloudVault explores Amazon S3 APIs using LocalStack without requiring a live AWS account.

| Service | Purpose |
|---|---|
| LocalStack S3 | Local object storage emulation |
| Boto3 | S3 API integration |
| Docker | Local cloud service environment |
| Amazon EC2 | Future application hosting |
| Amazon RDS | Future database deployment |
| AWS IAM | Future cloud access management |

## Development Status

The initial AI-assisted prototype is undergoing incremental technical review, testing and source code publication.

## Future Enhancements

- Production AWS deployment
- File encryption and versioning
- Automated backup and recovery
- Continuous integration and deployment

## Author

**Chetana Phalke**

[GitHub](https://github.com/BuiltWithChetna)
