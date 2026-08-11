from datetime import datetime, timezone
import os
import time

import requests
from flask import Flask, jsonify

app = Flask(__name__)

SERVICE_NAME = "service-a"
SERVICE_PORT = 3001
CONSUL_URL = os.getenv("CONSUL_URL", "http://consul:8500")


def register_with_consul():
    payload = {
        "ID": SERVICE_NAME,
        "Name": SERVICE_NAME,
        "Address": SERVICE_NAME,
        "Port": SERVICE_PORT,
        "Check": {
            "HTTP": f"http://{SERVICE_NAME}:{SERVICE_PORT}/health",
            "Interval": "10s",
            "Timeout": "5s"
        }
    }

    for attempt in range(1, 11):
        try:
            response = requests.put(
                f"{CONSUL_URL}/v1/agent/service/register",
                json=payload,
                timeout=5
            )

            response.raise_for_status()

            print(f"{SERVICE_NAME} registered with Consul")
            return

        except requests.RequestException as error:
            print(
                f"Consul registration failed "
                f"(attempt {attempt}/10): {error}"
            )

            if attempt < 10:
                time.sleep(3)

    raise RuntimeError(
        f"Could not register {SERVICE_NAME} with Consul"
    )


@app.get("/info")
def info():
    return jsonify({
        "service": SERVICE_NAME,
        "timestamp": datetime.now(timezone.utc).isoformat()
    })


@app.get("/health")
def health():
    return jsonify({
        "status": "healthy",
        "service": SERVICE_NAME
    })

@app.get("/discover/<service_name>")
def discover(service_name):
    response = requests.get(
        f"{CONSUL_URL}/v1/health/service/{service_name}",
        params={"passing": "true"},
        timeout=5
    )

    response.raise_for_status()

    services = response.json()

    if not services:
        return jsonify({
            "error": f"Service '{service_name}' not found"
        }), 404

    service = services[0]["Service"]

    return jsonify({
        "service": service["Service"],
        "address": service["Address"],
        "port": service["Port"]
    })


@app.get("/call/<service_name>")
def call_service(service_name):
    response = requests.get(
        f"{CONSUL_URL}/v1/health/service/{service_name}",
        params={"passing": "true"},
        timeout=5
    )

    response.raise_for_status()

    services = response.json()

    if not services:
        return jsonify({
            "error": f"Service '{service_name}' not found"
        }), 404

    service = services[0]["Service"]

    service_url = (
        f"http://{service['Address']}:{service['Port']}/info"
    )

    service_response = requests.get(
        service_url,
        timeout=5
    )

    service_response.raise_for_status()

    return jsonify({
        "discovered_service": {
            "name": service["Service"],
            "address": service["Address"],
            "port": service["Port"]
        },
        "response": service_response.json()
    })






if __name__ == "__main__":
    register_with_consul()
    app.run(host="0.0.0.0", port=SERVICE_PORT)
