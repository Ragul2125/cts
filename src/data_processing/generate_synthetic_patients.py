# This script uses Groq to generate realistic patient test cases
# Requires GROQ_API_KEY

import os
from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate
from dotenv import load_dotenv

load_dotenv()

OUTPUT_DIR = "data/synthetic_patients"
os.makedirs(OUTPUT_DIR, exist_ok=True)

llm = ChatGroq(model_name="llama3-70b-8192", temperature=0.7)

prompt = ChatPromptTemplate.from_template(
    """Generate 5 unique patient clinical notes for a "Prior Authorization" test.
    
    Make them diverse:
    1. One Clear Approval (Hernia, > 2 years tenure)
    2. One Clear Denial (Cosmetic Surgery)
    3. One Denial due to Waiting Period (Cataract, < 2 years tenure)
    4. One Complex Case (Knee MRI, missing PT reports)
    5. One Maternity Case (Check if covered)
    
    Format each as a separate block starting with "--- PATIENT FILE START ---"
    Include:
    - Patient Name
    - Policy ID (Use: SBI_001, MAX_001, or UNI_001)
    - Member Since (Date)
    - Procedure Requested
    - Detailed Clinical History (Narrative text)
    """
)

def generate():
    print("Generating Synthetic Data...")
    chain = prompt | llm
    result = chain.invoke({})
    
    # Simple splitting logic (In a real app, we'd use structured output)
    cases = result.content.split("--- PATIENT FILE START ---")
    
    for i, case in enumerate(cases):
        if not case.strip(): continue
        filename = f"{OUTPUT_DIR}/synthetic_case_{i}.txt"
        with open(filename, "w") as f:
            f.write(case.strip())
        print(f"Saved: {filename}")

if __name__ == "__main__":
    # check for key
    if not os.environ.get("GROQ_API_KEY"):
        print("Error: Set GROQ_API_KEY first.")
    else:
        generate()
