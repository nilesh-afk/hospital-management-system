# 🏥 Apex Care — Enterprise Hospital Management System

<div align="center">

![Python](https://img.shields.io/badge/Python-3.11+-3776AB?style=for-the-badge&logo=python&logoColor=white)
![SQLite](https://img.shields.io/badge/SQLite-ACID_Compliant-003B57?style=for-the-badge&logo=sqlite&logoColor=white)
![Tkinter](https://img.shields.io/badge/Tkinter-GUI_Framework-FF6F00?style=for-the-badge)
![License](https://img.shields.io/badge/License-MIT-10B981?style=for-the-badge)
![Architecture](https://img.shields.io/badge/Architecture-Clean_%2B_SOLID-7C3AED?style=for-the-badge)
![Auth](https://img.shields.io/badge/Auth-PBKDF2_SHA256-EF4444?style=for-the-badge&logo=shield&logoColor=white)
![CI](https://img.shields.io/badge/CI/CD-GitHub_Actions-181717?style=for-the-badge&logo=github-actions&logoColor=white)

**A production-grade, enterprise healthcare management desktop application built with Python, Tkinter, and SQLite — architected to the standards of Epic Systems, Cerner, and Google Engineering.**

[🚀 Features](#-features) • [🛠 Tech Stack](#-tech-stack) • [📂 Architecture](#-architecture) • [🔐 Security](#-security) • [🚀 Getting Started](#-getting-started) • [🧪 Testing](#-testing)

</div>

---

## 🌟 Overview

**Apex Care HMS** is a fully modular, multi-role Healthcare Management System designed to replace educational-grade single-file desktop apps with an enterprise-grade, production-ready clinical platform.

Engineered from the ground up using **Clean Architecture**, **SOLID Principles**, **PBKDF2 Password Hashing**, **Normalized SQLite Database Persistence**, and a **Modern Dark UI** — this application demonstrates the full spectrum of senior-level software engineering competencies.

---

## ✨ Features

### 🔐 Authentication & Security
- **Secure Login Portal** with PBKDF2/SHA-256 password hashing + unique salts per user
- **Role-Based Access Control (RBAC)**: Admin, Doctor, Receptionist, Pharmacist
- **Audit Logging**: Every CREATE, UPDATE, DELETE operation is logged to `logs/hms_audit.log`
- **Parameterized SQL queries** — zero SQL injection vulnerability
- **Input Sanitization**: HTML/script tags stripped from all user inputs

### 📊 Clinical Dashboard
- Real-time analytics: Total Patients, Total Prescriptions, System Health
- Dynamic Canvas Bar Charts: Gender Distribution, Blood Group Distribution
- Role-aware welcome header with live date display

### 👥 Patient Management
- Full Patient Registration & CRUD (Create, Read, Update, Delete)
- Live Search across Patient ID, Name, and Phone fields
- One-click CSV Export of the entire patient registry
- Data persisted across sessions in SQLite

### 💊 Prescription Management
- Structured prescription entry with 14 data fields
- Full prescription history browsing in Treeview
- Text report export to `exports/` directory
- Linked to patient records via foreign key integrity

### 📋 Legacy Records View
- **Preserves original hospital.py workflow 100%** — no features removed
- Prescription generator, date stamper, and clear functions fully operational
- Modern dark-themed, styled UI replacing the original grey interface

### 📁 Data Exports
- Patient Registry → CSV
- Prescription → Clinical Text Report (`.txt`)

---

## 🛠 Tech Stack

| Layer | Technology |
|---|---|
| Language | Python 3.11+ |
| GUI Framework | Tkinter + ttk |
| Database | SQLite 3 (via `sqlite3` stdlib) |
| Security | PBKDF2/SHA-256 (hashlib) |
| Architecture | Clean Architecture + Repository Pattern |
| Testing | Pytest + pytest-cov |
| CI/CD | GitHub Actions |
| Exports | csv (stdlib), txt reports |

---

## 📂 Architecture

```
hospital-management-system/
│
├── main.py                         # Enterprise Entry Point
├── hospital.py                     # Original Application (preserved)
│
├── app/
│   ├── config/settings.py          # Centralized Configuration & Constants
│   ├── database/
│   │   ├── db_manager.py           # Connection Pool & Schema Initializer
│   │   └── schema.py               # Normalized Table DDL & Index Scripts
│   ├── models/                     # Domain Entity Dataclasses
│   │   ├── user.py
│   │   ├── patient.py
│   │   └── prescription.py
│   ├── repositories/               # Data Access Layer (Repository Pattern)
│   │   ├── user_repository.py
│   │   ├── patient_repository.py
│   │   └── prescription_repository.py
│   ├── services/                   # Business Logic Layer
│   │   ├── auth_service.py         # Authentication & Session Management
│   │   ├── patient_service.py      # Patient Registration & Operations
│   │   ├── analytics_service.py    # Real-time Dashboard Metrics
│   │   └── export_service.py       # CSV & Text Report Generation
│   ├── validators/validators.py    # Input Validation & Sanitization Rules
│   ├── utilities/
│   │   ├── security.py             # PBKDF2 Hashing & Sanitization
│   │   └── logger.py               # Structured Audit Logging
│   └── ui/
│       ├── theme.py                # Dark/Light Color Palette Tokens
│       ├── components.py           # Reusable Widgets (Cards, Charts, Toasts)
│       └── main_window.py          # Main Application View (Login + Screens)
│
├── tests/
│   └── test_core.py                # Unit Tests — Security, Validators
│
├── data/                           # hospital_enterprise.db (auto-created)
├── logs/                           # hms_audit.log (auto-created)
├── exports/                        # Generated Reports & CSV exports
│
├── .github/workflows/ci.yml        # GitHub Actions CI/CD
├── requirements.txt
└── README.md
```

---

## 🔐 Security

| Control | Implementation |
|---|---|
| Password Storage | PBKDF2 + SHA-256, 100,000 iterations, unique random salt per user |
| SQL Injection | 100% Parameterized queries — no string interpolation in SQL |
| Input Sanitization | HTML/script tag stripping on all user inputs |
| Audit Trail | Full action logging: user, action, timestamp, record affected |
| RBAC | Role-based menu and action permissions enforced at service layer |

---

## 🚀 Getting Started

### Prerequisites
```bash
python3 --version  # Requires Python 3.11+
```

### Installation
```bash
git clone https://github.com/nilesh-afk/hospital-management-system.git
cd hospital-management-system
pip install -r requirements.txt
```

### Run the Enterprise Application
```bash
python3 main.py
```

### Default Login Credentials

| Role | Username | Password |
|---|---|---|
| Admin | `admin` | `admin123` |
| Doctor | `doctor` | `doctor123` |
| Receptionist | `receptionist` | `recep123` |
| Pharmacist | `pharmacist` | `pharm123` |

### Run Original Application (Preserved)
```bash
python3 hospital.py
```

---

## 🧪 Testing

```bash
# Run full test suite
pytest tests/ -v

# Run with coverage report
pytest tests/ --cov=app --cov-report=term-missing
```

---

## 🗄 Database Schema

The system uses a fully normalized SQLite relational schema with:
- **10 Tables**: users, patients, doctors, medicines, prescriptions, prescription_items, appointments, billing, audit_logs
- **Foreign Key Constraints** with CASCADE delete
- **Indexed columns** on all frequently queried fields (patient_id, appointment_date)

---

## 🏛 Design Patterns Applied

- **Repository Pattern**: Data access abstracted behind repository interfaces
- **Service Layer Pattern**: Business logic decoupled from UI and database
- **Domain Model Pattern**: Rich, type-safe entity dataclasses
- **Dependency Injection**: Services receive repository dependencies via constructor
- **Observer Pattern**: Toast notifications for real-time UI feedback

---

## 📄 License

MIT License — Free to use, modify, and distribute.

---

## 👨‍💻 Author

**Nilesh Pandey** ([@nilesh-afk](https://github.com/nilesh-afk))  
Full Stack Developer & AI/ML Enthusiast  
[GitHub](https://github.com/nilesh-afk) • [Email](mailto:pandeynilesh734@gmail.com)
