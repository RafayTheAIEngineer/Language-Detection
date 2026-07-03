# Language Detection App 🌍

I built a simple Language Detection App. It takes any text and tells you the language instantly. 

I split this project into two parts. The backend runs on FastAPI. The frontend uses Streamlit. They talk to each other seamlessly. 

## Tech Stack 🛠️
- **Backend:** FastAPI (Python)
- **Frontend:** Streamlit
- **Core Logic:** `langdetect` library
- **Server:** Uvicorn

## Key Features ✨
- **Fast Detection:** It identifies the language in milliseconds.
- **Clean UI:** I designed a simple and beautiful web interface.
- **Smart Error Handling:** It handles numbers, symbols, and emojis without crashing. It guides the user to enter valid words.
- **Full Language Names:** It maps short codes (like "ur") to full names (like "Urdu") for better readability.
- **Hidden Details:** Users can open a dropdown box to see extra technical details.


## ⚙️ How to Run This Project Locally

Follow these quick steps to get the application running on your machine.

**1. Clone the repository**
```bash
git clone [https://github.com/RafayTheAIEngineer/Language-Detection.git](https://github.com/RafayTheAIEngineer/Language-Detection.git)
cd Language-Detection
```

**2. Install the required dependencies**
```bash
pip install -r requirements.txt
```

**3. Start the FastAPI Backend**
Open a terminal and fire up the backend server:
```bash
uvicorn main:app --reload
```
(Note: Replace main with the name of your FastAPI Python file if it's different).

**4. Launch the Streamlit Frontend**
Open a second terminal window and run the dashboard:
```bash
streamlit run app.py
```
(Note: Replace app with the name of your Streamlit Python file if it's different).
