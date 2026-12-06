# ============================================================
# SUMMARIES: SAVE A READABLE ORDER SUMMARY FILE
#
# JSON files are for the program.
# A summary text file is for people (to print or send).
# ============================================================

# Built-in module for file paths
from pathlib import Path

# Our own modules
from draft_orders import format_item, get_draft_order
from storage import DATA_FOLDER


# The folder for summary files: data/summaries
SUMMARY_FOLDER = DATA_FOLDER / "summaries"


# ------------------------------------------------------------
# BUILD THE SUMMARY TEXT (LOGIC: NO INPUT, NO PRINT)
# ------------------------------------------------------------

def build_summary_text(order: dict) -> str:
    """
    Return the order summary as text.
    """

    lines = [
        "ORDER SUMMARY",
        f"Order ID: {order['order_id']}",
        f"Created: {order['created_at']}",
        f"Status: {order['status']}",
        ""
    ]

    for item in order["items"]:

        lines.append(format_item(item))

    lines.append("")

    lines.append(f"Total: Rs {order['total']}")

    # Join the lines with a new line between them.
    return "\n".join(lines) + "\n"


# ------------------------------------------------------------
# SAVE THE SUMMARY FILE (LOGIC: NO INPUT, NO PRINT)
# ------------------------------------------------------------

def save_order_summary(order: dict, folder: Path = SUMMARY_FOLDER) -> Path:
    """
    Save the order summary to a text file, like data/summaries/D1001.txt.
    Return the path of the file.
    """

    # Create the folder if it does not exist.
    folder.mkdir(parents=True, exist_ok=True)

    path = folder / f"{order['order_id']}.txt"

    with open(path, "w", encoding="utf-8") as file:

        file.write(build_summary_text(order))

    return path


# ------------------------------------------------------------
# MENU (ASKS THE USER AND SHOWS THE RESULT)
# ------------------------------------------------------------

def save_summary_menu() -> None:
    """
    Ask for a draft order ID and save its summary file.
    """

    print("\n========== SAVE ORDER SUMMARY ==========")

    try:

        order_id = input("Draft Order ID (for example D1001): ")

        order = get_draft_order(order_id)

        path = save_order_summary(order)

        print(build_summary_text(order))

        print(f"Summary saved: data/summaries/{path.name}")

    except ValueError as error:

        print("Error:", error)
