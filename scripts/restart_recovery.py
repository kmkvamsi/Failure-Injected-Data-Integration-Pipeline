import json
import os
from logger import logger

CHECKPOINT_FILE = "config/checkpoint.json"

# -----------------------------
# Load checkpoint
# -----------------------------
def load_checkpoint():
    if not os.path.exists(CHECKPOINT_FILE):
        return 0

    with open(CHECKPOINT_FILE, "r") as file:
        data = json.load(file)

    return data["last_completed_step"]


# -----------------------------
# Save checkpoint
# -----------------------------
def save_checkpoint(step):

    with open(CHECKPOINT_FILE, "w") as file:
        json.dump({"last_completed_step": step}, file, indent=4)


# -----------------------------
# Dummy ETL Steps
# -----------------------------
def load_customers():
    print("Loading Customers...")
    logger.info("Customers Loaded")


def load_products():
    print("Loading Products...")
    logger.info("Products Loaded")


def load_orders():

    print("Loading Orders...")

    logger.info("Orders Loading")

    # Simulate Failure
    raise Exception("Database Connection Lost while Loading Orders")


def load_payments():
    print("Loading Payments...")
    logger.info("Payments Loaded")


# -----------------------------
# Main Pipeline
# -----------------------------
steps = [
    load_customers,
    load_products,
    load_orders,
    load_payments
]

checkpoint = load_checkpoint()

print(f"Resuming from Step {checkpoint + 1}")

for i in range(checkpoint, len(steps)):

    try:

        steps[i]()

        save_checkpoint(i + 1)

    except Exception as e:

        logger.error(str(e))

        print("Pipeline Failed")

        print(e)

        break