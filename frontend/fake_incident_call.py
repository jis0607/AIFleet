import json
import time
from datetime import datetime

import requests

# ============================================
# AIFleet - Fake Production Incident Generator
# ============================================

WEBHOOK_URL = "https://satvikn8n.app.n8n.cloud/webhook/incident-analysis"

payload = {
    "service": "payment-api",
    "status": 500,
    "error": "Database timeout",
    "environment": "production"
}


def print_header():
    print("=" * 65)
    print("🚨 AIFleet - Fake Production Incident Generator")
    print("=" * 65)


def print_payload():
    print("\n📤 Sending Incident")
    print("-" * 65)
    print(json.dumps(payload, indent=4))


def main():

    print_header()

    print(f"\n🕒 Time       : {datetime.now().strftime('%d-%m-%Y %H:%M:%S')}")
    print(f"🌐 Endpoint   : {WEBHOOK_URL}")

    print_payload()

    try:

        start = time.perf_counter()

        response = requests.post(
            WEBHOOK_URL,
            json=payload,
            timeout=30
        )

        end = time.perf_counter()

        elapsed = (end - start) * 1000

        print("\n" + "=" * 65)
        print("📥 Response Received")
        print("=" * 65)

        print(f"Status Code  : {response.status_code}")
        print(f"Latency      : {elapsed:.2f} ms")

        print("\n📄 Response Body")
        print("-" * 65)

        try:
            print(json.dumps(response.json(), indent=4))
        except Exception:
            print(response.text)

    except requests.exceptions.Timeout:
        print("\n❌ Request Timed Out")

    except requests.exceptions.ConnectionError:
        print("\n❌ Unable to connect to n8n")

    except requests.exceptions.RequestException as e:
        print(f"\n❌ Error : {e}")


if __name__ == "__main__":
    main()