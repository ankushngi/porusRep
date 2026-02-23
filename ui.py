# ui.py
import ttkbootstrap as ttk
from ttkbootstrap.constants import *
from ttkbootstrap.widgets.tableview import Tableview
from ttkbootstrap.widgets import Meter
import tkinter as tk
from tkinter import filedialog
from datetime import datetime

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


def create_reports_tab(parent, notebook):
    frame = ttk.Frame(parent)
    frame.pack(fill="both", expand=True, padx=20, pady=20)

    ttk.Label(
        frame,
        text="Incident Reporting & Threat Log",
        font="-size 18 -weight bold"
    ).pack(pady=(0, 10))

    # Last refresh timestamp
    last_refresh_var = tk.StringVar(value="Last update: never")
    ttk.Label(
        frame,
        textvariable=last_refresh_var,
        font=("Consolas", 10)
    ).pack(anchor="w", pady=(0, 5))

    # Log display area
    log_text = ttk.Text(
        frame,
        wrap="word",
        font=("Consolas", 11),
        height=20,
        bg="#1e1e38",
        fg="#e0e0ff",
        insertbackground="white"
    )
    log_text.pack(fill="both", expand=True)

    scrollbar = ttk.Scrollbar(frame, orient="vertical", command=log_text.yview)
    scrollbar.pack(side="right", fill="y")
    log_text.configure(yscrollcommand=scrollbar.set)

    log_text.config(state="disabled")

    # Color tags
    log_text.tag_configure("high",   foreground="#ff4d4d")     # vivid red
    log_text.tag_configure("medium", foreground="#ffa500")     # orange
    log_text.tag_configure("low",    foreground="#66ff99")     # light green

    def refresh_log():
        from data import all_threats

        log_text.config(state="normal")
        log_text.delete("1.0", "end")

        if not all_threats:
            log_text.insert("end", "No threats detected yet.\n")
        else:
            log_text.insert("end", "Porous-Shield Threat Log\n")
            log_text.insert("end", "═══════════════════════════════════════════════════════════════\n")
            log_text.insert("end", f"Total threats recorded: {len(all_threats)}\n")
            log_text.insert("end", f"Showing up to the last 50 entries (most recent first)\n\n")

            for t in reversed(all_threats[-50:]):
                line = f"{t['time']:<8}   {t['type']:<18}   {t['ip']:<18}   ({t['country']:<10})   Score: {t['score']:>3}\n"

                # Choose color
                if t['score'] > 80:
                    tag = "high"
                elif t['score'] > 60:
                    tag = "medium"
                else:
                    tag = "low"

                log_text.insert("end", line, tag)

        log_text.config(state="disabled")
        log_text.see("end")

        last_refresh_var.set(f"Last update: {datetime.now().strftime('%H:%M:%S')}")

    def download_log():
        from data import all_threats

        if not all_threats:
            tk.messagebox.showinfo("No Data", "Nothing to save yet.")
            return

        # Prepare content
        content = ["Porous-Shield Threat Log Export"]
        content.append(f"Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
        content.append(f"Total threats: {len(all_threats)}\n")
        content.append("Time       Threat Type         IP                 Country     Score")
        content.append("-" * 70)

        for t in reversed(all_threats):
            line = f"{t['time']:<10} {t['type']:<19} {t['ip']:<18} {t['country']:<12} {t['score']:>5}"
            content.append(line)

        # Ask where to save
        file_path = filedialog.asksaveasfilename(
            defaultextension=".txt",
            filetypes=[("Text files", "*.txt"), ("All files", "*.*")],
            title="Save Threat Log"
        )

        if file_path:
            try:
                with open(file_path, "w", encoding="utf-8") as f:
                    f.write("\n".join(content))
                tk.messagebox.showinfo("Success", f"Log saved to:\n{file_path}")
            except Exception as e:
                tk.messagebox.showerror("Error", f"Failed to save file:\n{str(e)}")

    # Buttons row
    btn_frame = ttk.Frame(frame)
    btn_frame.pack(pady=12, fill="x")

    ttk.Button(
        btn_frame,
        text="Refresh Now",
        bootstyle="primary",
        width=18,
        command=refresh_log
    ).pack(side="left", padx=8)

    ttk.Button(
        btn_frame,
        text="Download Log (.txt)",
        bootstyle="success",
        width=18,
        command=download_log
    ).pack(side="left", padx=8)

    # Auto-refresh loop
    def start_auto_refresh():
        if notebook.select() == str(parent):
            refresh_log()
        parent.after(10000, start_auto_refresh)  # 10 seconds

    parent.after(2000, start_auto_refresh)
    parent.after(500, refresh_log)


def create_response_tab(parent):
    ttk.Label(
        parent,
        text="Quick Defense Actions",
        font="-size 18"
    ).pack(pady=40)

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