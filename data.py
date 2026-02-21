# data.py
import random
from datetime import datetime
from ttkbootstrap.widgets import ToastNotification
import tkinter.messagebox as messagebox   # IMPORTANT - this was missing before

threat_types = ["Port Scan", "Brute Force", "Malware", "Phishing", "DDoS", "Suspicious Login"]
countries = ["USA", "Russia", "China", "India", "Germany", "Unknown", "Brazil"]

all_threats = []

def fake_new_threat(meter, table, root):
    threat = {
        "time": datetime.now().strftime("%H:%M:%S"),
        "ip": f"192.168.{random.randint(0,255)}.{random.randint(0,255)}",
        "country": random.choice(countries),
        "type": random.choice(threat_types),
        "score": random.randint(40, 99)
    }
    all_threats.append(threat)

    values = (threat["time"], threat["ip"], threat["country"], threat["type"], threat["score"])
    table.insert_row('end', values=values)

    if all_threats:
        avg = sum(t["score"] for t in all_threats) // len(all_threats)
        meter['amountused'] = avg
        meter['bootstyle'] = "danger" if avg > 75 else "warning" if avg > 50 else "info"

    if random.random() < 0.3:
        ToastNotification(
            title="ALERT - New Threat",
            message=f"{threat['type']} from {threat['ip']} ({threat['country']})",
            duration=3500,
            bootstyle="danger",
            position=(50, 50)
        ).show_toast()

    root.after(random.randint(3000, 7000), lambda: fake_new_threat(meter, table, root))


def generate_report():
    if not all_threats:
        messagebox.showwarning("No Data", "No threats detected yet!")
        return

    msg = "Porous-Shield Incident Report\n\n"
    msg += f"Total threats: {len(all_threats)}\n\nRecent:\n"
    for t in all_threats[-8:]:
        msg += f"{t['time']} | {t['type']} | {t['ip']} ({t['country']}) | Score: {t['score']}\n"

    print(msg)
    messagebox.showinfo("Report Generated", msg + "\n\n(Printed to console too)")


def block_ip():
    if not all_threats:
        ToastNotification(title="No Threats", message="Nothing to block.", bootstyle="info").show_toast()
        return

    last = all_threats[-1]
    ip = last["ip"]
    ToastNotification(
        title="Action Taken",
        message=f"Blocked IP: {ip} ({last['country']})\n(simulated)",
        duration=5000,
        bootstyle="success"
    ).show_toast()
    print(f"[BLOCKED] {ip} - {last['type']} ({last['time']})")