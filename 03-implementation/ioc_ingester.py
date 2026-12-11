import json
import requests
import urllib3

# Suppress insecure request warnings (for local lab only)
urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

# MISP Configuration
MISP_URL = "https://localhost:8081"
MISP_API_KEY = "YOUR_API_KEY_HERE" # We will update this after MISP starts

def create_misp_event(ioc_file):
    """Reads a JSON file and pushes it to MISP as an Event."""
    
    # 1. Read the intelligence data
    with open(ioc_file, 'r') as file:
        intel_data = json.load(file)

    headers = {
        "Authorization": MISP_API_KEY,
        "Accept": "application/json",
        "Content-Type": "application/json"
    }

    # 2. Build the MISP Event structure
    event = {
        "Event": {
            "info": f"CTI: {intel_data['event_name']} - {intel_data['threat_actor']}",
            "distribution": "0", # 0 = Your organisation only (for lab safety)
            "threat_level_id": "1", # 1 = High
            "analysis": "2", # 2 = Completed
            "Attribute": []
        }
    }

    # 3. Add the IOCs as Attributes
    for ioc in intel_data['iocs']:
        event["Event"]["Attribute"].append({
            "type": ioc["type"],
            "value": ioc["value"],
            "category": "Network activity" if ioc["type"] in ["ip-dst", "domain"] else "Payload delivery",
            "to_ids": True, # Generate IDS (Intrusion Detection System) rules
            "comment": ioc["comment"]
        })

    # 4. Push to MISP
    print(f"Ingesting Event: {intel_data['event_name']}")
    response = requests.post(
        f"{MISP_URL}/events",
        headers=headers,
        json=event,
        verify=False
    )

    if response.status_code == 200:
        print("SUCCESS: Threat Intelligence successfully ingested into MISP.")
        print(f"Event ID: {response.json().get('Event', {}).get('id')}")
    else:
        print(f"FAILED: {response.status_code}")
        print(response.text)

if __name__ == "__main__":
    print("Starting CTI Ingestion Pipeline...")
    create_misp_event("mock_iocs.json")