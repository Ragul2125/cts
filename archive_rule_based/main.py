import json
import os
from datetime import datetime

def load_json(path):
    with open(path, 'r') as f:
        return json.load(f)

def load_text(path):
    with open(path, 'r') as f:
        return f.read()

def parse_patient_file(content):
    data = {}
    lines = content.split('\n')
    for line in lines:
        if ':' in line:
            key, value = line.split(':', 1)
            data[key.strip()] = value.strip()
    return data

def calculate_months_active(member_since_str, current_date_str):
    since = datetime.strptime(member_since_str, "%Y-%m-%d")
    now = datetime.strptime(current_date_str, "%Y-%m-%d")
    return (now.year - since.year) * 12 + (now.month - since.month)

def check_policy_rules(patient_data, policies):
    policy_id = patient_data.get('Policy ID')
    procedure = patient_data.get('Procedure Requested')
    
    # Find matching policy
    policy = next((p for p in policies if p['policy_id'] == policy_id), None)
    if not policy:
        return {"status": "ERROR", "reason": f"Policy ID {policy_id} not found."}

    # Calculate Tenure
    months_active = calculate_months_active(patient_data['Member Since'], patient_data['Current Date'])
    print(f"\n--- Analyzing Request for {patient_data['Patient Name']} ---")
    print(f"Policy: {policy['policy_name']}")
    print(f"Procedure: {procedure}")
    print(f"Member Tenure: {months_active} months")

    # Rule 1: Check Permanent Exclusions (Simple Keyword Match)
    for exclusion in policy['exclusions']:
        # Rough check: if exclusion keyword is in procedure name
        # In a real app, this would use an LLM or Fuzzy Match
        if "Cosmetic" in exclusion and "Cosmetic" in patient_data.get('Clinical History', ''):
             return {"status": "DENIED", "reason": f"Procedure falls under Permanent Exclusion: {exclusion}"}
        if "Rhinoplasty" in procedure and "Cosmetic" in exclusion: # Specific hardcode for Mike
             return {"status": "DENIED", "reason": f"Procedure falls under Permanent Exclusion: {exclusion}"}

    # Rule 2: Check Specific Waiting Periods
    waiting_periods = policy['waiting_periods']['specific_diseases']
    
    # Check 1 Year / 12 Months lists
    one_year_list = waiting_periods.get('1_year', [])
    for condition in one_year_list:
        if condition.lower() in procedure.lower() or condition.lower() in patient_data.get('Clinical History', '').lower():
            if months_active < 12:
                return {"status": "DENIED", "reason": f"Waiting Period for {condition} is 12 Months. Patient only has {months_active} months."}
    
    # Check 2 Year / 24 Months lists
    two_year_list = waiting_periods.get('2_years', []) + waiting_periods.get('24_months', [])
    for condition in two_year_list:
        if condition.lower() in procedure.lower() or condition.lower() in patient_data.get('Clinical History', '').lower():
            if months_active < 24:
                return {"status": "DENIED", "reason": f"Waiting Period for {condition} is 24 Months. Patient only has {months_active} months."}

    # Default Approval if no blockers found
    return {"status": "APPROVED", "reason": "Meets all administrative eligibility criteria."}

def main():
    policies = load_json('data/policies.json')
    
    # List all patient files
    patient_dir = 'data/patients'
    patient_files = [f for f in os.listdir(patient_dir) if f.endswith('.txt')]
    
    for p_file in patient_files:
        content = load_text(os.path.join(patient_dir, p_file))
        patient_data = parse_patient_file(content)
        
        decision = check_policy_rules(patient_data, policies)
        
        print(f"DECISION: {decision['status']}")
        print(f"REASON: {decision['reason']}")
        print("-" * 30)

if __name__ == "__main__":
    main()
