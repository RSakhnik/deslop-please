from decimal import Decimal, ROUND_HALF_UP

POLICIES = {"basic": Decimal("1.00"), "plus": Decimal("1.20")}


def calculate(subtotal, policy):
    return (Decimal(subtotal) * POLICIES[policy]).quantize(
        Decimal("0.01"), rounding=ROUND_HALF_UP
    )


def quote(subtotal, selected_policy, store):
    store.append((calculate(subtotal, selected_policy), "basic"))


def display(record):
    amount, policy = record
    return {"amount": int(amount), "policy": policy}
