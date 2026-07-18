import asyncio
asyncio.set_event_loop(asyncio.new_event_loop())

import pyshark
from collections import Counter
import csv

capture = pyshark.FileCapture('traffic.pcapng')

protocols = Counter()
ips = Counter()

alerts = []

packet_count = 0

for packet in capture:
    packet_count += 1

    try:
        protocols[packet.highest_layer] += 1
    except:
        pass

    try:
        ips[packet.ip.src] += 1
    except:
        pass
import pandas as pd

protocol_data = pd.DataFrame(
    protocols.items(),
    columns=["Protocol", "Count"]
)

protocol_data.to_csv(
    "analysis_results.csv",
    index=False
)

# Detection Rules

if protocols["DNS"] > 200:
    alerts.append("High DNS Activity Detected")

if protocols["ICMP"] > 50:
    alerts.append("Possible Ping Sweep Detected")

if protocols["TCP"] > 500:
    alerts.append("High TCP Traffic Observed")

# Detection Rules

if protocols["DNS"] > 200:
    alerts.append("High DNS Activity Detected")

if protocols["ICMP"] > 50:
    alerts.append("Possible Ping Sweep Detected")

if protocols["TCP"] > 500:
    alerts.append("High TCP Traffic Observed")

# Save Alerts

with open("alerts.csv", "w", newline="") as file:
    writer = csv.writer(file)

    writer.writerow(["Alert"])

    for alert in alerts:
        writer.writerow([alert])

print("\n=== ALERTS ===")

for alert in alerts:
    print(alert)
capture.close()