# Video 11 capstone: order, refund and ticket tools (python tools.py runs without an API key)
from langchain.tools import tool

ORDERS = {
    "A-1001": {"plan": "Pro", "amount": 29.00, "date": "2026-12-01", "status": "paid"},
    "A-1002": {"plan": "Pro", "amount": 29.00, "date": "2026-12-01", "status": "duplicate"},
    "A-1003": {"plan": "Business", "amount": 99.00, "date": "2026-11-15", "status": "paid"},
}
TICKETS = []

@tool
def get_order(order_id: str) -> str:
    """Look up an order by its ID, like A-1001."""
    order = ORDERS.get(order_id.strip().upper())
    if order is None:
        return f"No order found with ID {order_id}."
    return (f"{order_id}: {order['plan']} plan, ${order['amount']:.2f}, "
            f"{order['date']}, {order['status']}")

@tool
def issue_refund(order_id: str, amount: float, reason: str) -> str:
    """Refund an order. A support agent must approve every refund."""
    order = ORDERS.get(order_id)
    if order is None or amount > order["amount"]:
        return "Refund refused: unknown order, or amount too high."
    # payments.refund(order_id, amount)   <- your payment provider goes here
    return f"Refund of ${amount:.2f} issued for {order_id}."

@tool
def create_ticket(summary: str, priority: str) -> str:
    """Hand the case to the human support team. priority: low, normal or high."""
    ticket_id = f"T-{1001 + len(TICKETS)}"
    TICKETS.append({"id": ticket_id, "summary": summary, "priority": priority})
    return f"Ticket {ticket_id} created with {priority} priority."

if __name__ == "__main__":
    print(get_order.invoke({"order_id": "A-1002"}))
    print(get_order.invoke({"order_id": "B-9"}))
    print(issue_refund.invoke({"order_id": "A-1002", "amount": 500, "reason": "test"}))
