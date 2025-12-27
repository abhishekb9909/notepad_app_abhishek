
import streamlit as st
import requests

# --- Configuration ---
API_BASE_URL = "http://127.0.0.1:8000"  # Replace with your FastAPI backend URL

# --- Authentication State ---
if 'token' not in st.session_state:
    st.session_state.token = None

# --- Helper Functions ---
def get_auth_headers():
    if st.session_state.token:
        return {"Authorization": f"Bearer {st.session_state.token}"}
    return {}

def login(username, password):
    try:
        response = requests.post(f"{API_BASE_URL}/token", data={"username": username, "password": password})
        if response.status_code == 200:
            st.session_state.token = response.json()["access_token"]
            return True
        else:
            st.error(f"Login failed: {response.json().get('detail')}")
            return False
    except requests.exceptions.RequestException as e:
        st.error(f"Error during login: {e}")
        return False

def get_tasks():
    try:
        headers = get_auth_headers()
        response = requests.get(f"{API_BASE_URL}/tasks/", headers=headers)
        response.raise_for_status()  # Raise an exception for bad status codes
        return response.json()
    except requests.exceptions.RequestException as e:
        if e.response and e.response.status_code == 401:
            st.warning("Please log in to view tasks.")
        else:
            st.error(f"Error fetching tasks: {e}")
        return []

def create_task(title, description):
    try:
        headers = get_auth_headers()
        task_data = {"title": title, "description": description, "status": "todo"}
        response = requests.post(f"{API_BASE_URL}/users/1/tasks/", json=task_data, headers=headers) # Assuming user_id 1 for now
        response.raise_for_status()
        return response.json()
    except requests.exceptions.RequestException as e:
        st.error(f"Error creating task: {e}")
        return None

# --- Streamlit UI ---
st.title("Task Management App")

# --- Authentication ---
if not st.session_state.token:
    st.header("Login")
    email = st.text_input("Email")
    password = st.text_input("Password", type="password")
    if st.button("Login"):
        if login(email, password):
            st.success("Logged in successfully!")
            st.experimental_rerun()
else:
    st.success("You are logged in.")
    if st.button("Logout"):
        st.session_state.token = None
        st.experimental_rerun()

    # --- Display Existing Tasks ---
    st.header("Existing Tasks")
    tasks = get_tasks()

    if tasks:
        for task in tasks:
            with st.expander(f"{task['title']} ({task['status']})"):
                st.write(task['description'])
    else:
        st.info("No tasks found or you are not logged in.")

    # --- Create New Task ---
    st.header("Create New Task")
    new_task_title = st.text_input("Title")
    new_task_description = st.text_area("Description")

    if st.button("Create Task"):
        if new_task_title:
            new_task = create_task(new_task_title, new_task_description)
            if new_task:
                st.success("Task created successfully!")
                st.experimental_rerun()
        else:
            st.warning("Please enter a title for the task.")
