from flask import Flask, render_template
from ping3 import ping
from datetime import datetime

app = Flask(__name__)

@app.route("/")
def home():

    devices = {
        "Google DNS": "8.8.8.8",
        "Cloudflare": "1.1.1.1",
        "Test Device": "10.255.255.1"
    }

    results = []

    for name, ip in devices.items():

        response = ping(ip)

        if response:
            status = "UP"
            latency = round(response * 1000, 2)

        else:
            status = "DOWN"
            latency = "N/A"

        results.append({
            "name": name,
            "ip": ip,
            "status": status,
            "latency": latency
        })

    total_devices = len(results)

    up_devices = sum(
        1 for device in results
        if device["status"] == "UP"
    )

    down_devices = sum(
        1 for device in results
        if device["status"] == "DOWN"
    )

    last_updated = datetime.now().strftime("%d-%m-%Y %H:%M:%S")

    return render_template(
        "dashboard.html",
        devices=results,
        total=total_devices,
        up=up_devices,
        down=down_devices,
        last_updated=last_updated
    )

app.run(debug=True)