# main.py
import ttkbootstrap as ttk
from ttkbootstrap.constants import *
from ttkbootstrap.widgets.tableview import Tableview
from ttkbootstrap.widgets import Meter
import tkinter.messagebox as messagebox

from data import fake_new_threat, generate_report, block_ip, all_threats
from ui import create_dashboard_tab, create_reports_tab, create_response_tab

def main():
    root = ttk.Window(themename="vapor", title="Porous-Shield", size=(1000, 720))

    # Header
    ttk.Label(
        root,
        text="Porous-Shield - Cyber Threat Dashboard",
        font="-size 24 -weight bold",
        bootstyle="inverse dark"
    ).pack(pady=12, fill="x")

    # Notebook (tabs container)
    notebook = ttk.Notebook(root)
    notebook.pack(fill="both", expand=True, padx=12, pady=8)

    tab_dash = ttk.Frame(notebook)
    tab_rep  = ttk.Frame(notebook)
    tab_resp = ttk.Frame(notebook)

    notebook.add(tab_dash, text="Dashboard")
    notebook.add(tab_rep,  text="Reports")
    notebook.add(tab_resp, text="Response")

    meter, table = create_dashboard_tab(tab_dash)
    create_reports_tab(tab_rep, notebook)      # ← must pass notebook here
    create_response_tab(tab_resp)

    # Start fake threat generation
    root.after(1500, lambda: fake_new_threat(meter, table, root))

    root.mainloop()


if __name__ == "__main__":
    main()