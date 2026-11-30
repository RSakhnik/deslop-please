def normalize(job):
    return {"name": job["name"].strip()}


def publish(job, transport):
    transport.append(job)


def submit(job, transport):
    cleaned = normalize(job)
    if not cleaned["name"]:
        return False
    publish(cleaned, transport)
    return True
