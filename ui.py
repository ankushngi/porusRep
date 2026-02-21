# ui.py
import ttkbootstrap as ttk
from ttkbootstrap.constants import *
from ttkbootstrap.widgets.tableview import Tableview
from ttkbootstrap.widgets import Meter

def create_dashboard_tab(parent):
    meter_frame = ttk.Frame(parent)
    meter_frame.pack(pady=25)

    meter = Meter(
        meter_frame,
        metersize=240,
        padding=15,
        amountused=0,
        subtext="Average Threat Score",
        interactive=False,
        bootstyle="info",
        stripethickness=12,
        arcrange=240,
        arcoffset=-120
    )
    meter.pack()

    columns = [
        {"text": "Time",        "stretch": True},
        {"text": "Source IP",   "stretch": True},
        {"text": "Country",     "stretch": True},
        {"text": "Threat Type", "stretch": True},
        {"text": "Score",       "stretch": False, "anchor": "center"}
    ]

    table = Tableview(
        parent,
        coldata=columns,
        rowdata=[],
        paginated=True,
        pagesize=10,
        autofit=True,
        autoalign=True,
        bootstyle="primary",
        stripecolor=("#2a2a4a", "#1e1e38")
    )
    table.pack(fill="both", expand=True, padx=10, pady=10)

    return meter, table


def create_reports_tab(parent):
    frame = ttk.Frame(parent)
    frame.pack(fill="both", expand=True, padx=20, pady=20)

    ttk.Label(
        frame,
        text="Incident Reporting & Threat Log",
        font="-size 18 -weight bold"
    ).pack(pady=(0, 20))

    # Scrollable text area - NO bootstyle here!
    log_text = ttk.Text(
        frame,
        wrap="word",
        font=("Consolas", 11),
        height=20,
        bg="#1e1e38",             # dark bg to match vapor theme
        fg="#e0e0ff",             # light text
        insertbackground="white"  # visible cursor
    )
    log_text.pack(fill="both", expand=True)

    # Scrollbar
    scrollbar = ttk.Scrollbar(frame, orient="vertical", command=log_text.yview)
    scrollbar.pack(side="right", fill="y")
    log_text.configure(yscrollcommand=scrollbar.set)

    # Make read-only initially
    log_text.config(state="disabled")

    def refresh_log():
        from data import all_threats   # import here to avoid circular issues

        log_text.config(state="normal")
        log_text.delete("1.0", "end")

        if not all_threats:
            log_text.insert("end", "No threats detected yet.\n")
        else:
            log_text.insert("end", "Porous-Shield Threat Log\n")
            log_text.insert("end", "═══════════════════════════════════════\n")
            log_text.insert("end", f"Total threats: {len(all_threats)}\n\n")

            for i, t in enumerate(reversed(all_threats[-20:]), 1):
                line = f"#{i:2d}  {t['time']}  |  {t['type']:<18}  |  {t['ip']}  ({t['country']})  |  Score: {t['score']}\n"
                log_text.insert("end", line)

        log_text.config(state="disabled")
        log_text.see("end")

    # Refresh button
    ttk.Button(
        frame,
        text="Refresh Log",
        bootstyle="primary",
        width=20,
        command=refresh_log
    ).pack(pady=15)

    # Initial refresh after 1 second
    parent.after(1000, refresh_log)


def create_response_tab(parent):
    ttk.Label(parent, text="Quick Defense Actions", font="-size 18").pack(pady=40)

    ttk.Button(
        parent,
        text="Block Last Detected IP",
        bootstyle="danger",
        command=lambda: __import__("data").block_ip()
    ).pack(pady=12, padx=80, fill="x")

    ttk.Button(
        parent,
        text="Send Team Alert",
        bootstyle="warning"
    ).pack(pady=12, padx=80, fill="x")