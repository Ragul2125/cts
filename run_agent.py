from src.agents.graph import app
import os
import glob

def run():
    print("--- Starting Prior Authorization Agent ---")
    
    files = glob.glob("data/patients/*.txt")
    print(f"Found {len(files)} patient files to process.\n")
    
    for file_path in files:
        with open(file_path, "r") as f:
            text = f.read()
            
        print(f"Processing: {os.path.basename(file_path)}")
        
        initial_state = {"patient_text": text}
        final_state = app.invoke(initial_state)
        
        print(f"Decision: {final_state.get('final_decision')}")
        print(f"Reason: {final_state.get('final_reason')}")
        print("-" * 50)

if __name__ == "__main__":
    run()
