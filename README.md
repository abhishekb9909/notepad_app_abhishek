# Task Management Application

This is a full-stack task management application built with a FastAPI backend and a Streamlit frontend.

## Backend (FastAPI)

The backend is a robust API built with FastAPI, providing endpoints for managing users, tasks, and authentication. It uses a database for data persistence and includes features for creating, reading, updating, and deleting tasks.

### Key Features:

- **Authentication:** The backend uses JWT (JSON Web Tokens) for authentication. Users can log in to receive a token, which is then used to authorize access to protected endpoints.
- **Task Management:** The API provides a comprehensive set of endpoints for managing tasks, including creating new tasks, retrieving existing tasks, and updating task details.
- **Database Integration:** The application is connected to a database (the specifics of which are defined in `database.py`) to store and manage user and task data.
- **Modular Structure:** The code is organized into routers for different functionalities (e.g., `tasks`, `auth`), making it easy to maintain and extend.

## Frontend (Streamlit)

The frontend is an interactive web application built with Streamlit, providing a user-friendly interface for interacting with the backend API.
zxc
### Key Features:

- **User Authentication:** Users can log in with their email and password. The frontend securely stores the authentication token and uses it to make authenticated requests to the backend.
- **Task Management:** The application displays a list of existing tasks and allows users to create new tasks through a simple form.
- **Real-time Updates:** The frontend automatically refreshes to display the latest data after a new task is created.

## Getting Started

### Prerequisites

- Python 3
- Pip

### Installation and Setup

1.  **Clone the repository:**

    ```bash
    git clone <repository-url>
    ```

2.  **Create and activate a virtual environment:**

    ```bash
    python -m venv .venv
    source .venv/bin/activate
    ```

3.  **Install the required dependencies:**

    ```bash
    pip install -r requirements.txt
    ```

### Running the Application

1.  **Start the backend server:**

    ```bash
    ./devserver.sh
    ```

    The FastAPI backend will be running at `http://127.0.0.1:8000`.

2.  **Run the frontend application:**

    ```bash
    streamlit run frontend.py
    ```

    The Streamlit frontend will be accessible in your web browser at the URL provided in the terminal (usually `http://localhost:8501`).

## Future Improvements

-   Implement user registration on the frontend.
-   Allow users to edit and delete tasks from the frontend.
-   Dynamically assign the user ID when creating tasks instead of using a hardcoded value.
-   Add more advanced task management features, such as setting due dates and priorities.
