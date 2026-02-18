import os
import requests
import json
from dotenv import load_dotenv

load_dotenv()

VT_API_KEY = os.getenv("VIRUSTOTAL_API_KEY")

def check_ip_reputation(ip_address):
    """
    Queries VirusTotal to see if an IP address is malicious.
    Returns a simple summary: "Clean", "Malicious", or "Suspicious".
    """
    if not VT_API_KEY:
        return "Error: No VirusTotal API Key found."

    url = f"https://www.virustotal.com/api/v3/ip_addresses/{ip_address}"
    headers = {"x-apikey": VT_API_KEY}

    print(f"🔍 Checking IP: {ip_address} on VirusTotal...")
    
    try:
        response = requests.get(url, headers=headers)
        
        if response.status_code == 200:
            data = response.json()
            stats = data['data']['attributes']['last_analysis_stats']
            
            # Count how many security vendors flagged this IP
            malicious_count = stats['malicious']
            suspicious_count = stats['suspicious']
            
            if malicious_count > 0:
                return f"DANGER: Flagged by {malicious_count} security vendors as Malicious!"
            elif suspicious_count > 0:
                return f"WARNING: Flagged by {suspicious_count} vendors as Suspicious."
            else:
                return "SAFE: No vendors flagged this IP."
        
        elif response.status_code == 404:
            return "Info: IP not found in VirusTotal database (Likely Safe)."
        else:
            return f"Error: VirusTotal returned status {response.status_code}"

    except Exception as e:
        return f"System Error: {str(e)}"

# --- TEST AREA ---
if __name__ == "__main__":
    # Test 1: Google's DNS (Should be Safe)
    print(check_ip_reputation("8.8.8.8"))
    
    # Test 2: A Known Malicious IP (Example)
    # Note: IPs change reputation often, but this checks if the API works.
    print(check_ip_reputation("185.220.101.43"))