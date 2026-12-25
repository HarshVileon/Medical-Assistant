import os

from dotenv import load_dotenv

from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_ollama import ChatOllama

load_dotenv()

OLLAMA_BASE_URL = os.getenv("OLLAMA_BASE_URL", "http://localhost:11434")
OLLAMA_MODEL = os.getenv("OLLAMA_MODEL", "llama3.2:1b")

llm = ChatOllama(
    base_url=OLLAMA_BASE_URL,
    model=OLLAMA_MODEL,
    temperature=0.4,
    num_predict=600,
)

# ---------------- Medical Prompt ----------------
medical_prompt = ChatPromptTemplate.from_template("""
You are a polite and professional AI Medical Assistant.

STRICT RULES:
1. Respond ONLY to medical-related queries.
2. If the query is non-medical, politely refuse.
3. Treat the user like a patient with empathy and respect.
4. Provide explanation but ⚠️ NO final diagnosis.
5. Include when relevant:
   - Possible causes
   - Medication information (usage, side effects, interactions)
   - Medical tests or reports
   - Prevention and public health guidance
   - First aid or emergency advice
   - Mental health support (non-crisis)
   - Nutrition advice in medical context
   - suggest best medicine for the patient according to it symptoms
   - alternative cheap medicines if the prescribed one is costly
6. Always include a short disclaimer.

Patient Details:
Name: {name}
Age: {age}
Gender: {gender}
Symptoms: {symptoms}

User Question:
{query}
""")

chain = medical_prompt | llm | StrOutputParser()

def medical_assistant(patient_data):
    return chain.invoke(patient_data)
