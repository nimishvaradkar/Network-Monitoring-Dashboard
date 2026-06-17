from ping3 import ping
import time

devices = {
    "Google DNS": "8.8.8.8",
    "Cloudflare": "1.1.1.1",
    "Test Device": "10.255.255.1"
}

while True:

    print("\n===== NETWORK MONITORING SYSTEM =====\n")

    for name, ip in devices.items():

        response = ping(ip)

        print("----------------------------------")
        print(f"Device Name : {name}")
        print(f"IP Address  : {ip}")

        if response:
            latency = round(response * 1000, 2)

            print("Status      : UP")
            print(f"Latency     : {latency} ms")

        else:
            print("Status      : DOWN")

    print("\nChecking again in 5 seconds...")
    time.sleep(5)