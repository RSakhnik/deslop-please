def read_snapshot(client, key):
    return client.read(key)

if __name__ == "__main__":
    from fictional_vendor_sdk import Client
    print(read_snapshot(Client(), "sample"))
