def refund_total(lines):
    return sum(lines)


def save_refund(lines, store):
    store["refund"] = refund_total(lines)


def reopen_refund(store):
    return max(0, store["refund"])
