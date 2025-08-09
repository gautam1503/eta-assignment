## HRM API Reference (Frontend Guide)

This document describes all public API endpoints exposed by the Django backend for the HRM app, focused on what a frontend engineer needs to integrate.

### Base URL

- All endpoints are under `http://localhost:8000/api/` during development.
- Interactive docs are at `http://localhost:8000/swagger/`.

## Authentication

- Scheme: JWT (Bearer) via `Authorization: Bearer <access_token>` header.
- Default permission: authenticated for most endpoints.
- Admin-only endpoints require a user with `is_staff = true`.

### Register

- Endpoint: `POST /api/register/`
- Body:
  - `username` (string, required)
  - `email` (string, required)
  - `password` (string, required)
- Response: `{ "username": string, "email": string }`

### Login (obtain tokens)

- Endpoint: `POST /api/login/` (alias of `POST /api/token/`)
- Body:
  - `username` (string, required)
  - `password` (string, required)
- Response: `{ "access": string, "refresh": string }`

### Refresh access token

- Endpoint: `POST /api/token/refresh/`
- Body: `{ "refresh": string }`
- Response: `{ "access": string }`

### Frontend integration notes

- Set `Authorization` header for all protected calls.
- Store `access` (short-lived) and `refresh` (long-lived) tokens client-side; refresh when 401.
- The provided frontend axios instance uses base URL `http://localhost:8000/api/` and reads `accessToken` from `localStorage`.
- Important: login uses `username` + `password` (not email) by default.

```ts
// axios instance (eta-frontend/src/utils/axios.ts)
import axios from "axios";
const api = axios.create({ baseURL: "http://localhost:8000/api/" });
api.interceptors.request.use((config) => {
  const token = localStorage.getItem("accessToken");
  if (token) config.headers.Authorization = `Bearer ${token}`;
  return config;
});
export default api;
```

## Conventions

- Content-Type: `application/json` for request/response bodies.
- Date formats:
  - Date: `YYYY-MM-DD` (e.g., leave start/end dates)
  - DateTime: ISO 8601 (e.g., task `deadline`)
- Pagination: DRF page-number pagination with `page` query param; responses shape:

```json
{
  "count": number,
  "next": string|null,
  "previous": string|null,
  "results": [...items]
}
```

- CORS: Allowed origin is `http://localhost:5173` (configure in backend settings if needed).

## Tasks API

All endpoints require authentication.

### List tasks

- GET `/api/tasks/`
- Query params:
  - `status`: `upcoming` | `missed` | `completed` (optional)
  - `search`: text matches `title` or `description` (optional)
  - `ordering`: `deadline` or `created_at` (optional, prefix with `-` for desc)
  - `page`: number (optional)
- Response: paginated list of Task objects.

### Retrieve task

- GET `/api/tasks/{id}/`

### Create task

- POST `/api/tasks/`
- Body:
  - `title` (string, required)
  - `description` (string, optional)
  - `deadline` (datetime ISO 8601, required)

### Update task

- PUT/PATCH `/api/tasks/{id}/`

### Delete task

- DELETE `/api/tasks/{id}/`

### Mark task complete

- POST `/api/tasks/{id}/mark_complete/`
- Response: task with `completed: true` and `status: "completed"`.

### Task object

```json
{
  "id": number,
  "title": string,
  "description": string|null,
  "deadline": string,         // ISO 8601
  "completed": boolean,
  "created_at": string,       // ISO 8601
  "updated_at": string,       // ISO 8601
  "status": "upcoming" | "missed" | "completed"
}
```

## Leave API

All employee endpoints require authentication; admin endpoints require `is_staff`.

### Health check

- GET `/api/leave/test/`
- Response: `{ "message": "Leave API is working!" }`

### Apply for leave (employee)

- POST `/api/leave/apply/`
- Body:
  - `reason` (string, required)
  - `start_date` (date `YYYY-MM-DD`, required)
  - `end_date` (date `YYYY-MM-DD`, required)
- Response: created Leave object (user, status, applied_at are server-controlled).

### View my leave status (employee)

- GET `/api/leave/status/`
- Response: list of your Leave objects (most recent first).

### Employee dashboard summary (employee)

- GET `/api/leave/dashboard/`
- Response:

```json
{
  "total_leaves": number,
  "pending_leaves": number,
  "approved_leaves": number,
  "rejected_leaves": number
}
```

### List all leave requests (admin)

- GET `/api/leave/admin/list/`
- Query params: `status` (optional) = `pending` | `approved` | `rejected`
- Response: list of Leave objects across all users.

### Approve/reject leave (admin)

- POST `/api/leave/approve/`
- Body: `{ "leave_id": number, "action": "approve" | "reject" }`
- Response: `{ "message": string, "leave_id": number, "status": "approved" | "rejected" }`
- Side-effects: approved leaves cached in Redis under key `approved_leaves`.

### Get approved leaves from cache (admin)

- GET `/api/leave/approved/`
- Response:

```json
{
  "approved_leaves": [
    {
      "id": number,
      "user": string,          // username
      "reason": string,
      "start_date": "YYYY-MM-DD",
      "end_date": "YYYY-MM-DD",
      "approved_at": string    // ISO 8601
    }
  ],
  "count": number
}
```

### Leave object

```json
{
  "id": number,
  "user": number,                 // user id
  "user_username": string,        // in list views
  "user_email": string,           // in list views
  "reason": string,
  "start_date": "YYYY-MM-DD",
  "end_date": "YYYY-MM-DD",
  "status": "pending" | "approved" | "rejected",
  "applied_at": string            // ISO 8601
}
```

## Errors

- 400: validation error (JSON body with field errors)
- 401: missing/invalid token
- 403: authenticated but not permitted (e.g., admin-only)
- 404: resource not found

## cURL examples

### Register

```bash
curl -X POST http://localhost:8000/api/register/ \
  -H 'Content-Type: application/json' \
  -d '{"username": "jane", "email": "jane@example.com", "password": "Passw0rd!"}'
```

### Login (obtain tokens)

```bash
curl -X POST http://localhost:8000/api/login/ \
  -H 'Content-Type: application/json' \
  -d '{"username": "jane", "password": "Passw0rd!"}'
```

### Refresh access token

```bash
curl -X POST http://localhost:8000/api/token/refresh/ \
  -H 'Content-Type: application/json' \
  -d '{"refresh": "<refresh_token>"}'
```

### List my tasks

```bash
curl -H 'Authorization: Bearer <access_token>' \
  'http://localhost:8000/api/tasks/?status=upcoming&ordering=-deadline&page=1'
```

### Create a task

```bash
curl -X POST http://localhost:8000/api/tasks/ \
  -H 'Authorization: Bearer <access_token>' \
  -H 'Content-Type: application/json' \
  -d '{"title": "Prepare report", "description": "Q3 numbers", "deadline": "2025-12-31T17:00:00Z"}'
```

### Apply for leave

```bash
curl -X POST http://localhost:8000/api/leave/apply/ \
  -H 'Authorization: Bearer <access_token>' \
  -H 'Content-Type: application/json' \
  -d '{"reason": "Medical", "start_date": "2025-08-10", "end_date": "2025-08-12"}'
```

### Admin: approve a leave request

```bash
curl -X POST http://localhost:8000/api/leave/approve/ \
  -H 'Authorization: Bearer <admin_access_token>' \
  -H 'Content-Type: application/json' \
  -d '{"leave_id": 42, "action": "approve"}'
```

## Misc

- Browsable API login (session-based, dev only): `http://localhost:8000/api-auth/login/`
- Swagger UI: `http://localhost:8000/swagger/`
