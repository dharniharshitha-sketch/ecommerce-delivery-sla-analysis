import csv
import random

# 1. GENERATE REALISTIC SHIPMENT LOGS (300 Orders)
random.seed(2026)
couriers = ["BlueDart", "Delhivery", "XpressBees", "Ecom Express"]
zones = ["Metro", "Tier-2 City", "Rural"]
promised_days_map = {"Metro": 2, "Tier-2 City": 4, "Rural": 6}

shipments = []
for i in range(1, 301):
    shipment_id = f"SHP-{7000 + i}"
    courier = random.choice(couriers)
    zone = random.choices(zones, weights=[0.50, 0.35, 0.15])[0]
    promised_days = promised_days_map[zone]
    order_value = round(random.uniform(300, 12000), 2)

    # Simulate realistic delivery days (some couriers/zones experience delays)
    actual_days = promised_days + random.choice([-1, 0, 0, 0, 1, 2])
    if courier == "Ecom Express" and zone == "Rural":
        actual_days += random.choice([1, 2, 3])
    actual_days = max(1, actual_days)  # Minimum 1 day delivery

    shipments.append({
        "Shipment_ID": shipment_id,
        "Courier": courier,
        "Zone": zone,
        "Order_Value_INR": order_value,
        "Promised_Days": promised_days,
        "Actual_Days": actual_days
    })

# 2. SLA COMPLIANCE & BOTTLENECK ANALYSIS
courier_stats = {c: {"total": 0, "on_time": 0, "total_delay_days": 0} for c in couriers}
zone_stats = {z: {"total": 0, "delayed": 0} for z in zones}
delayed_orders = []

for s in shipments:
    courier = s["Courier"]
    zone = s["Zone"]
    delay = s["Actual_Days"] - s["Promised_Days"]

    courier_stats[courier]["total"] += 1
    zone_stats[zone]["total"] += 1

    if delay <= 0:
        s["Status"] = "On-Time"
        s["Delay_Days"] = 0
        courier_stats[courier]["on_time"] += 1
    else:
        s["Status"] = "Delayed"
        s["Delay_Days"] = delay
        courier_stats[courier]["total_delay_days"] += delay
        zone_stats[zone]["delayed"] += 1
        delayed_orders.append(s)

# 3. PRINT EXECUTIVE SUMMARY
overall_sla = ((len(shipments) - len(delayed_orders)) / len(shipments)) * 100
at_risk_revenue = sum(o["Order_Value_INR"] for o in delayed_orders)

print("=== E-COMMERCE DELIVERY SLA PERFORMANCE ===")
print(f"Total Shipments Analyzed : {len(shipments)}")
print(f"Overall On-Time SLA Rate : {overall_sla:.1f}%")
print(f"Delayed Shipments        : {len(delayed_orders)}")
print(f"Revenue in Delayed Orders: INR {at_risk_revenue:,.2f}\n")

print("--- Courier Partner Scorecard ---")
for courier, data in sorted(
    courier_stats.items(),
    key=lambda x: x[1]["on_time"] / x[1]["total"],
    reverse=True
):
    sla_pct = (data["on_time"] / data["total"]) * 100
    delayed_count = data["total"] - data["on_time"]
    avg_delay = (data["total_delay_days"] / delayed_count) if delayed_count else 0.0
    print(f"{courier:<14} | SLA: {sla_pct:5.1f}% | Delayed: {delayed_count:2d}/{data['total']} | Avg Delay: {avg_delay:.1f} days")

print("\n--- Delay Rate by Delivery Zone ---")
for zone, data in zone_stats.items():
    delay_pct = (data["delayed"] / data["total"]) * 100
    print(f"{zone:<14} | Delay Rate: {delay_pct:5.1f}% ({data['delayed']}/{data['total']} orders)")

# 4. EXPORT DELAYED ORDERS FOR OPERATIONS AUDIT
with open("delayed_shipments_audit.csv", "w", newline="") as file:
    fieldnames = ["Shipment_ID", "Courier", "Zone", "Order_Value_INR", "Promised_Days", "Actual_Days", "Delay_Days"]
    writer = csv.DictWriter(file, fieldnames=fieldnames)
    writer.writeheader()
    for row in delayed_orders:
        writer.writerow({k: row[k] for k in fieldnames})

print("\nSaved 'delayed_shipments_audit.csv' successfully.")