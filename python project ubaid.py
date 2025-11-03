import tkinter as tk
from tkinter import ttk, messagebox

# ==================== DATA ==================== #
flights = [
    # --- New York ---
    {"destination": "New York", "flight_no": "AI101", "gate": "A2", "time": "08:30 AM", "status": "On Time", "airline": "Air India", "terminal": "T3"},
    {"destination": "New York", "flight_no": "BA202", "gate": "A5", "time": "10:00 AM", "status": "Delayed", "airline": "British Airways", "terminal": "T2"},
    {"destination": "New York", "flight_no": "DL303", "gate": "A1", "time": "09:45 AM", "status": "On Time", "airline": "Delta Airlines", "terminal": "T1"},
    # --- London ---
    {"destination": "Srinagar", "flight_no": "AI404", "gate": "B2", "time": "12:00 PM", "status": "On Time", "airline": "Air India", "terminal": "T3"},
    {"destination": "London", "flight_no": "BA505", "gate": "B5", "time": "02:10 PM", "status": "Cancelled", "airline": "British Airways", "terminal": "T2"},
    {"destination": "London", "flight_no": "VS606", "gate": "B3", "time": "01:00 PM", "status": "On Time", "airline": "Virgin Atlantic", "terminal": "T2"},
    # --- Dubai ---
    {"destination": "Dubai", "flight_no": "EK707", "gate": "C2", "time": "05:15 PM", "status": "Delayed", "airline": "Emirates", "terminal": "T3"},
    {"destination": "Dubai", "flight_no": "AI808", "gate": "C4", "time": "06:00 PM", "status": "On Time", "airline": "Air India", "terminal": "T3"},
    {"destination": "Dubai", "flight_no": "QR909", "gate": "C6", "time": "07:30 PM", "status": "On Time", "airline": "Qatar Airways", "terminal": "T3"},
    # --- Paris ---
    {"destination": "Paris", "flight_no": "AF010", "gate": "B4", "time": "03:00 PM", "status": "On Time", "airline": "Air France", "terminal": "T2"},
    {"destination": "Paris", "flight_no": "AI909", "gate": "B6", "time": "04:20 PM", "status": "Delayed", "airline": "Air India", "terminal": "T3"},
    {"destination": "Paris", "flight_no": "EK123", "gate": "B1", "time": "05:00 PM", "status": "On Time", "airline": "Emirates", "terminal": "T3"},
    # --- Other Cities ---
    {"destination": "Tokyo", "flight_no": "JL404", "gate": "C3", "time": "01:30 PM", "status": "On Time", "airline": "Japan Airlines", "terminal": "T1"},
    {"destination": "Singapore", "flight_no": "SQ505", "gate": "A1", "time": "07:45 PM", "status": "On Time", "airline": "Singapore Airlines", "terminal": "T2"},
    {"destination": "Sydney", "flight_no": "QF010", "gate": "A3", "time": "11:15 PM", "status": "On Time", "airline": "Qantas", "terminal": "T1"},
    {"destination": "Delhi", "flight_no": "AI909", "gate": "C5", "time": "10:30 PM", "status": "Delayed", "airline": "Air India", "terminal": "T3"},
    {"destination": "Mumbai", "flight_no": "AI808", "gate": "B6", "time": "09:00 PM", "status": "On Time", "airline": "Air India", "terminal": "T3"},
]

# ==================== MAIN APP ==================== #
root = tk.Tk()
root.title("SKY Route - Flight Information System")
root.geometry("900x600")
root.configure(bg="#f2f5f7")

# ---------- Title ---------- #
title_label = tk.Label(
    root,
    text="SKY Route✈️  Flight Information System",
    font=("Segoe UI", 24, "bold"),
    bg="#f2f5f7",
    fg="#2b2b2b"
)
title_label.pack(pady=25)

# ---------- Search Frame ---------- #
search_frame = tk.Frame(root, bg="white", bd=0, relief="flat")
search_frame.pack(pady=10, padx=30, fill="x")

search_label = tk.Label(
    search_frame,
    text="Enter Destination:",
    font=("Segoe UI", 14, "bold"),
    bg="white",
    fg="#333"
)
search_label.pack(side="left", padx=20, pady=15)

dest_entry = ttk.Entry(search_frame, font=("Segoe UI", 14))
dest_entry.pack(side="left", padx=10, expand=True, fill="x")

# ---------- Treeview for results ---------- #
style = ttk.Style()
style.configure("Treeview.Heading", font=("Segoe UI", 14, "bold"))
style.configure("Treeview", font=("Segoe UI", 13), rowheight=35)

tree = ttk.Treeview(
    root,
    columns=("Flight No", "Destination", "Gate", "Time", "Status"),
    show="headings"
)
tree.pack(pady=20, fill="both", expand=True)

for col in ("Flight No", "Destination", "Gate", "Time", "Status"):
    tree.heading(col, text=col)
    tree.column(col, anchor="center")

# ---------- Search Logic ---------- #
def search_flights():
    destination = dest_entry.get().strip().title()
    results = [f for f in flights if f["destination"] == destination]
    for row in tree.get_children():
        tree.delete(row)
    if results:
        for f in results:
            tree.insert("", "end", values=(f["flight_no"], f["destination"], f["gate"], f["time"], f["status"]))
    else:
        messagebox.showinfo("No Flights", "No flights found for this destination.")

search_button = tk.Button(
    search_frame,
    text="Search",
    command=search_flights,
    font=("Segoe UI", 12, "bold"),
    bg="#0078d7",
    fg="white",
    activebackground="#005a9e",
    relief="flat",
    padx=20,
    pady=5
)
search_button.pack(side="right", padx=20)

# ---------- On Row Click: Show Detailed Info ---------- #
def show_flight_details(event):
    selected = tree.focus()
    if not selected:
        return
    values = tree.item(selected, "values")
    flight_no = values[0]

    # find that flight in list
    flight = next((f for f in flights if f["flight_no"] == flight_no), None)
    if flight:
        top = tk.Toplevel(root)
        top.title(f"Flight Details - {flight['flight_no']}")
        top.geometry("400x350")
        top.config(bg="white")

        tk.Label(top, text="Flight Details", font=("Segoe UI", 18, "bold"), bg="white").pack(pady=15)

        for key, val in flight.items():
            if key != "destination":
                tk.Label(
                    top,
                    text=f"{key.title()}: {val}",
                    font=("Segoe UI", 13),
                    bg="white",
                    fg="#333"
                ).pack(anchor="w", padx=30, pady=5)

        tk.Button(top, text="Close", command=top.destroy,
                  font=("Segoe UI", 11, "bold"), bg="#0078d7",
                  fg="white", relief="flat", padx=15, pady=5).pack(pady=15)

tree.bind("<Double-1>", show_flight_details)

# ---------- Footer ---------- #
footer_label = tk.Label(
    root,
    text="© 2025 FlyQuery  |  Designed for Airport Departures",
    font=("Segoe UI", 10),
    bg="#f2f5f7",
    fg="#666"
)
footer_label.pack(pady=10)

root.mainloop()
