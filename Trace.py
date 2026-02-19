# IpTracer.py
import requests

def trace_ip():
    ip = input("Enter IP address (or press Enter for your own IP): ").strip()
    
    if ip == "":
        url = "http://ip-api.com/json/"
    else:
        url = f"http://ip-api.com/json/{ip}"

    try:
        response = requests.get(url, timeout=10)
        data     = response.json()

        if data["status"] == "success":
            print(f"""
╔══════════════════════════════════════════════════╗
║               IP TRACE RESULTS                   ║
╠══════════════════════════════════════════════════╣
║  IP Address   : {data.get('query', 'N/A'):<33}║
║  Country      : {data.get('country', 'N/A'):<33}║
║  Region       : {data.get('regionName', 'N/A'):<33}║
║  City         : {data.get('city', 'N/A'):<33}║
║  ZIP Code     : {data.get('zip', 'N/A'):<33}║
║  Latitude     : {str(data.get('lat', 'N/A')):<33}║
║  Longitude    : {str(data.get('lon', 'N/A')):<33}║
║  Timezone     : {data.get('timezone', 'N/A'):<33}║
║  ISP          : {data.get('isp', 'N/A'):<33}║
║  Organization : {data.get('org', 'N/A'):<33}║
║  AS           : {data.get('as', 'N/A'):<33}║
╚══════════════════════════════════════════════════╝
            """)
        else:
            print(f"[❌] Failed to trace IP: {data.get('message', 'Unknown error')}")

    except requests.exceptions.Timeout:
        print("[⏱️] Request timed out.")
    except requests.exceptions.ConnectionError:
        print("[🚫] Connection error. Check your internet.")
    except Exception as e:
        print(f"[❌] Error: {e}")