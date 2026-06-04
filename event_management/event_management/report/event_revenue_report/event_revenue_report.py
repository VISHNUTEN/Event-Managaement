# event_revenue_report.py

import frappe

def execute(filters=None):
    columns = [
        "Event:Link/F E Event:200",
        "Bookings:Int:100",
        "Revenue:Currency:150"
    ]

    data = []

    events = frappe.get_all("F E Event", fields=["name"])

    for event in events:
        bookings = frappe.get_all(
            "Event booking",
            filters={"event": event.name},
            fields=["total_amount"]
        )

        revenue = sum(b.total_amount or 0 for b in bookings)

        data.append([
            event.name,
            len(bookings),
            revenue
        ])

    return columns, data