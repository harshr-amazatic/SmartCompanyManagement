# Smart Company Management System API

A professional Django REST Framework (DRF) backend API designed to manage companies, employees (users), roles, employment histories, projects, and project assignments. This project features secure JWT authentication, granular object-level permissions, automatic request timing logging, and OpenAPI integration with Swagger documentation.

---

## Table of Contents

- [Prerequisites](#prerequisites)
- [Project Setup](#project-setup)
  - [1. Clone the Repository](#1-clone-the-repository)
  - [2. Virtual Environment Setup](#2-virtual-environment-setup)
  - [3. Install Dependencies](#3-install-dependencies)
- [PostgreSQL Configuration](#postgresql-configuration)
  - [1. Create Database](#1-create-database)
  - [2. Configure Environment Variables](#2-configure-environment-variables)
- [Database Migrations](#database-migrations)
- [Superuser Creation](#superuser-creation)
- [Running the Development Server](#running-the-development-server)
- [Authentication (JWT)](#authentication-jwt)
  - [Obtaining JWT Tokens](#obtaining-jwt-tokens)
  - [Refreshing Access Token](#refreshing-access-token)
  - [Using the Token in Requests](#using-the-token-in-requests)
- [Permissions & Access Control](#permissions--access-control)
- [API Endpoints Directory](#api-endpoints-directory)
  - [Authentication & API Documentation](#authentication--api-documentation)
  - [Companies App](#companies-app)
  - [Employees App](#employees-app)
  - [Projects App](#projects-app)

---

## Prerequisites

Ensure you have the following installed on your system:
- **Python 3.10+** (Required for Django 6.1)
- **PostgreSQL** (Ensure the service is running)
- **pip** (Python package installer)

---

## Project Setup

### 1. Clone the Repository
Navigate to your desired directory and extract or clone the project:
```bash
cd SmartCompanyManagement
```

### 2. Virtual Environment Setup
Create a virtual environment (`venv`) to isolate dependencies:

**On Windows:**
```powershell
# Create the virtual environment
python -m venv venv

# Activate using PowerShell
.\venv\Scripts\Activate.ps1

# Or activate using Command Prompt (CMD)
.\venv\Scripts\activate.bat
```

**On macOS / Linux:**
```bash
# Create the virtual environment
python3 -m venv venv

# Activate the virtual environment
source venv/bin/activate
```

### 3. Install Dependencies
Install all required libraries specified in [requirements.txt](file:///d:/SmartCompanyManagement/requirements.txt):
```bash
pip install -r requirements.txt
```

---

## PostgreSQL Configuration

This application uses PostgreSQL as its main database adapter (`psycopg2-binary`). You need to configure a local database and provide credentials in a `.env` file.

### 1. Create Database
Open your PostgreSQL shell (`psql`) or a GUI tool like PgAdmin, DBeaver, or pgcli, and run the following command to create a new database:
```sql
CREATE DATABASE SmartCompanyManagement;
```

### 2. Configure Environment Variables
Create a file named `.env` in the root folder of the project ([SmartCompanyManagement](file:///d:/SmartCompanyManagement/)) if it does not already exist, and define your PostgreSQL connection details:

```env
DB_NAME=SmartCompanyManagement
DB_USER=your_postgres_user
DB_PASSWORD=your_postgres_password
DB_HOST=localhost
DB_PORT=5432
```

> [!NOTE]
> Make sure to replace `your_postgres_user` and `your_postgres_password` with your actual local PostgreSQL database credentials.

---

## Database Migrations

Apply database schemas to your newly created PostgreSQL database using Django's migration command.

```bash
# Generate migrations if any model changes are made
python manage.py makemigrations

# Apply migrations to database
python manage.py migrate
```

---

## Superuser Creation

To access the Django Admin panel or perform administrative operations on restricted endpoints, create a superuser account:

```bash
python manage.py createsuperuser
```

Provide the requested details:
- **Username**
- **Email address**
- **Password**
- **Mobile number** & **Gender** (Since the project uses a custom User model: `employees.User`)

---

## Running the Development Server

Start the local Django development server:

```bash
python manage.py runserver
```

The application will be accessible at: `http://127.0.0.1:8000/`

- **Django Admin Panel:** [http://127.0.0.1:8000/admin/](http://127.0.0.1:8000/admin/)
- **Swagger Documentation (UI):** [http://127.0.0.1:8000/api/docs/](http://127.0.0.1:8000/api/docs/)
- **OpenAPI Schema (Raw JSON):** [http://127.0.0.1:8000/api/schema/](http://127.0.0.1:8000/api/schema/)

---

## Authentication (JWT)

This project uses `djangorestframework-simplejwt` to secure API endpoints via JSON Web Tokens.

### Obtaining JWT Tokens
Send a `POST` request with user credentials to receive both access and refresh tokens.

- **Endpoint:** `POST /api/token/`
- **Request Body (JSON):**
  ```json
  {
    "username": "your_username",
    "password": "your_password"
  }
  ```
- **Response Format:**
  ```json
  {
    "refresh": "<refresh_token_string>",
    "access": "<access_token_string>"
  }
  ```

### Refreshing Access Token
Access tokens expire in **30 minutes**. You can request a new access token without re-entering credentials by using your refresh token (valid for **9 days**).

- **Endpoint:** `POST /api/token/refresh/`
- **Request Body (JSON):**
  ```json
  {
    "refresh": "<refresh_token_string>"
  }
  ```
- **Response Format:**
  ```json
  {
    "access": "<new_access_token_string>"
  }
  ```

### Using the Token in Requests
To access protected endpoints, add the access token to the HTTP header:

```http
Authorization: Bearer <access_token_string>
```

---

## Permissions & Access Control

The API utilizes custom permissions to control resources:

| Permission Name | Class Definition | Scope & Rules |
| :--- | :--- | :--- |
| **IsAuthenticated** | `rest_framework.permissions.IsAuthenticated` | The user must be logged in with a valid JWT token. (Applied by default globally). |
| **IsAdminOrReadOnly** | `employees.permissions.IsAdminOrReadOnly` | Open for read-only actions (`GET`, `HEAD`, `OPTIONS`) to all users; write actions (`POST`, `PUT`, `PATCH`, `DELETE`) are restricted to staff users (`is_staff=True`). |
| **IsOwnerOrAdmin** | `employees.permissions.IsOwnerOrAdmin` | Restricts detail operations (`GET`, `PUT`, `PATCH`, `DELETE`) to the user themselves (where `obj == request.user`) or any admin/staff user. |

---

## API Endpoints Directory

All local endpoints are structured under the `/api/` path.

### Authentication & API Documentation

| Method | Endpoint | Description | Auth Required |
| :--- | :--- | :--- | :--- |
| `POST` | `/api/token/` | Obtain Access & Refresh token | No |
| `POST` | `/api/token/refresh/` | Refresh Access token using Refresh token | No |
| `GET` | `/api/schema/` | Fetch raw OpenAPI schema | Yes |
| `GET` | `/api/docs/` | Interactive Swagger UI API documentation | Yes |

### Companies App
Manages company profiles. Handled by `CompanyViewSet`.

- **Access Rule:** Uses `IsAdminOrReadOnly` permission. Anyone can view companies; only Admin/Staff can write/modify.

| Method | Endpoint | Description |
| :--- | :--- | :--- |
| `GET` | `/api/companies/` | List all companies |
| `POST` | `/api/companies/` | Create a new company (Admin Only) |
| `GET` | `/api/companies/{id}/` | Retrieve details of a specific company |
| `PUT` | `/api/companies/{id}/` | Update a company (Admin Only) |
| `PATCH` | `/api/companies/{id}/` | Partially update a company (Admin Only) |
| `DELETE` | `/api/companies/{id}/` | Delete a company (Admin Only) |

### Employees App
Manages roles, user/employee accounts, and their career histories.

#### Roles
Handled by `RoleViewSet`.
- **Access Rule:** `IsAuthenticated` (Uses default global setting).

| Method | Endpoint | Description |
| :--- | :--- | :--- |
| `GET` | `/api/roles/` | List all roles |
| `POST` | `/api/roles/` | Create a new role |
| `GET` | `/api/roles/{id}/` | Retrieve a role's description |
| `PUT` | `/api/roles/{id}/` | Update role details |
| `PATCH` | `/api/roles/{id}/` | Partially update role details |
| `DELETE` | `/api/roles/{id}/` | Delete a role |

#### Users / Employees
Handled by `UserViewSet`.
- **Access Rule:** Uses `IsAuthenticated` and `IsOwnerOrAdmin`. Access to user detail endpoints is restricted to the account owner or Admins.
- **Filtering/Searching/Ordering:** Supported on list endpoint.

| Method | Endpoint | Description |
| :--- | :--- | :--- |
| `GET` | `/api/users/` | List all users (Paginated, Search: `username`, `first_name`, `last_name`) |
| `POST` | `/api/users/` | Create a new user (Registrations/Admin creation) |
| `GET` | `/api/users/me/` | Get authenticated user's profile |
| `GET` | `/api/users/current-employees/` | Retrieve users currently marked as actively employed |
| `GET` | `/api/users/{id}/` | Retrieve specific user information |
| `GET` | `/api/users/{id}/details/` | Retrieve detailed profile data of the user |
| `PUT` | `/api/users/{id}/` | Complete update of user profile |
| `PATCH` | `/api/users/{id}/` | Partial update of user profile |
| `DELETE` | `/api/users/{id}/` | Delete user profile |

#### Employment History
Handled by `EmploymentHistoryViewSet`.
- **Access Rule:** `IsAuthenticated` (Uses default global setting).

| Method | Endpoint | Description |
| :--- | :--- | :--- |
| `GET` | `/api/employment-history/` | List employment history records |
| `POST` | `/api/employment-history/` | Create employment record (e.g. hire an employee) |
| `GET` | `/api/employment-history/{id}/` | View details of an employment history event |
| `PUT` | `/api/employment-history/{id}/` | Update employment record |
| `PATCH` | `/api/employment-history/{id}/` | Partially update employment record |
| `DELETE` | `/api/employment-history/{id}/` | Delete employment record |

### Projects App
Manages client/internal projects and employee assignments.

#### Projects
Handled by `ProjectViewSet`.
- **Access Rule:** `IsAuthenticated` (Uses default global setting).
- **Filtering/Searching/Ordering:** Supported on list endpoint.

| Method | Endpoint | Description |
| :--- | :--- | :--- |
| `GET` | `/api/projects/` | List all projects (Search: `name`, Filter: `company`) |
| `POST` | `/api/projects/` | Create a new project |
| `GET` | `/api/projects/{id}/` | Retrieve project information |
| `GET` | `/api/projects/{id}/current-employees/` | Get list of currently assigned employees to this project |
| `PUT` | `/api/projects/{id}/` | Update project details |
| `PATCH` | `/api/projects/{id}/` | Partially update project details |
| `DELETE` | `/api/projects/{id}/` | Delete a project |

#### Project Assignments
Handled by `ProjectAssignmentViewSet`.
- **Access Rule:** `IsAuthenticated` (Uses default global setting).

| Method | Endpoint | Description |
| :--- | :--- | :--- |
| `GET` | `/api/project-assignments/` | List all project assignment records |
| `POST` | `/api/project-assignments/` | Assign an employee to a project |
| `GET` | `/api/project-assignments/{id}/` | Retrieve details of a project assignment |
| `PUT` | `/api/project-assignments/{id}/` | Update project assignment details |
| `PATCH` | `/api/project-assignments/{id}/` | Partially update project assignment details |
| `DELETE` | `/api/project-assignments/{id}/` | End or delete a project assignment |
