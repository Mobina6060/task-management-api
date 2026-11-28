\# API Contract



\## Project: Task Management API



\### 1. Resources



\- Users

\- Tasks



\### 2. Users Endpoints



| Method | Endpoint | Description | Status Code |

|---|---|---|---|

| GET | /users | Get all users | 200 |

| POST | /users | Create user | 200 |



\### 3. Tasks Endpoints



| Method | Endpoint | Description | Status Code |

|---|---|---|---|

| GET | /tasks | Get all tasks | 200 |

| POST | /tasks | Create task | 200 |



\### 4. Additional Status Codes



\- 400: Bad Request

\- 404: Not Found

\- 422: Validation Error



\### 5. Architecture



```mermaid

flowchart TD

&#x20;   A\[Client / Swagger UI] --> B\[FastAPI Application]

&#x20;   B --> C\[Users Module]

&#x20;   B --> D\[Tasks Module]

&#x20;   C --> E\[Users Data]

&#x20;   D --> F\[Tasks Data]

```



\### 6. Technologies



\- Python

\- FastAPI

\- Uvicorn



\### 7. Description



The application provides REST API endpoints for creating and retrieving users and tasks.



Data is currently stored in memory.

