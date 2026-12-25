# 🩺 AI Medical Assistant using Ollama, LangChain & Streamlit

This project is an AI-powered Medical Assistant that responds strictly to medical-related queries and provides safe educational guidance.

⚠️ It does NOT provide final diagnosis and does not replace professional medical advice.

---

## 🚀 Features

- Patient detail input (name, age, gender, symptoms)
- Answers only medical queries
- Polite, patient-friendly responses
- Explains possible causes (no diagnosis)
- Medication info (usage, side effects, interactions)
- Suggested medical tests and reports
- Public health and prevention guidance
- First aid and emergency advice
- Mental health support (non-crisis)
- Nutrition advice in medical context
- Rejects non-medical questions safely

---

## 🧠 Tech Stack

- Python 3.10
- Streamlit
- LangChain
- Ollama (local model runtime)
- Llama 3.2 (default model)
- python-dotenv

---

## 📁 Project Structure



medical-assistant-ai/
│
├── app.py
├── langchain_helper.py
├── requirements.txt
├── .env
└── README.md


---

## ⚙️ Installation

### Step 1: Create Virtual Environment
```bash
python -m venv venv
venv\Scripts\activate
```

### Step 2: Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 3: Install and download an Ollama model
Install Ollama from https://ollama.com/, start it, then run:
```bash
ollama pull llama3.2
```

The app uses `llama3.2` by default. To use another model already downloaded in Ollama, set `OLLAMA_MODEL` before starting the app:
```powershell
$env:OLLAMA_MODEL = "llama 3.2:1b"
```

### Step 4: Run the application
```bash
streamlit run app.py
```


 Author
**Name:** Harsh Singh
**Field:** Computer Science Engineering | AI | Machine Learning | Data Engineering |
**Email:** iamharshsingh567@gmail.com 
**LinkedIn:** https://www.linkedin.com/in/
**GitHub:** https://github.com/HarshVileon/

