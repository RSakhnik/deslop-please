def handle(message, queue, storage):
    queue.ack(message)
    storage.save(message)
