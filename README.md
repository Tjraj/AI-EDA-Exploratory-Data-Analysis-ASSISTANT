# 🧠 AI-Powered EDA Assistant

Upload any CSV or Excel file and get instant AI-generated insights powered by Groq (Llama 3).

## Features
- Auto data profiling
- Visual charts — distributions, correlations, missing values
- AI-generated business insights
- Ask questions about your data in plain English
- Download insights as TXT or PDF

## How to Run

### Step 1 — Clone the project
git clone https://github.com/Tjraj/AI-EDA-exploratory-data-analysis-ASSISTANT.git
cd AI-EDA-exploratory-data-analysis-ASSISTANT

### Step 2 — Install libraries
pip install -r requirements.txt

### Step 3 — Add your API key
Create a .env file and add:
GROQ_API_KEY=your_groq_key_here
Get a free key at https://console.groq.com

### Step 4 — Run the app
streamlit run app.py

## Tech Stack
Python · Pandas · Matplotlib · Seaborn · Streamlit · Groq API · FPDF