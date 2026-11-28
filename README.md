\# Task Management API



A REST API for managing users and tasks using Python and FastAPI.



\## Technologies

\- Python

\- FastAPI

\- Uvicorn

\- Docker

\- Pytest

\- Git and GitHub



\## Features

\- Get all users

\- Create a new user

\- Get all tasks

\- Create a new task

\- Duplicate ID validation



\## Project Structure



```text

task-management-api/

├── app/

│   ├── \_\_init\_\_.py

│   ├── main.py

│   ├── users.py

│   └── tasks.py

├── tests/

│   └── test\_api.py

├── Dockerfile

├── .dockerignore

├── requirements.txt

├── API\_CONTRACT.md

└── README.md

```



\## Run Locally



Install dependencies:



```bash

pip install -r requirements.txt

```



Start the server:



```bash

uvicorn app.main:app --reload

```



Open API documentation:



http://127.0.0.1:8000/docs



\## Run Tests



```bash

python -m pytest -v

```



\## Docker



Build image:



```bash

docker build -t task-management-api .

```



Run container:



```bash

docker run -d --name task-api-container -p 8000:8000 task-management-api

```



Note: Docker image build and container execution have not yet been verified.



\## API Endpoints



| Method | Endpoint | Description |

|---|---|---|

| GET | /users | Get users |

| POST | /users | Create user |

| GET | /tasks | Get tasks |

| POST | /tasks | Create task |



\## Testing



Five test cases have been created and successfully executed.



\## Project Purpose



Educational project for practicing REST API development, Git, Docker, testing, and CI/CD.

