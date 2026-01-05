from opcua import Client
from datetime import datetime
import time
import pandas as pd
import os

SERVER_URL = "opc.tcp://localhost:4840"
OUTPUT_DIR = "output"

os.makedirs(OUTPUT_DIR, exist_ok=True)

def get_filename():
    return f"{OUTPUT_DIR}/OPC_Log_{datetime.now().strftime('%Y-%m-%d_%H')}.csv"

client = Client(SERVER_URL)

try:
    client.connect()
    print("Connected to OPC UA Server")

    # Get Objects node
    objects = client.get_objects_node()

    # Get DummyTags object by browsing
    dummy_obj = None
    for child in objects.get_children():
        if child.get_browse_name().Name == "DummyTags":
            dummy_obj = child
            break

    if dummy_obj is None:
        raise Exception("DummyTags object not found")

    # Get all Tag variables dynamically
    tag_nodes = dummy_obj.get_children()

    print(f"Found {len(tag_nodes)} tags")

    while True:
        now = datetime.now()
        epoch = int(time.time())

        values = [node.get_value() for node in tag_nodes]

        data = {
            "Timestamp": now.strftime("%Y-%m-%d %H:%M:%S"),
            "EpochUTC": epoch,
        }

        for i, val in enumerate(values, start=1):
            data[f"Tag{i}"] = val

        df = pd.DataFrame([data])
        filename = get_filename()

        df.to_csv(
            filename,
            mode="a",
            header=not os.path.exists(filename),
            index=False
        )

        print("Logged data at", data["Timestamp"])
        time.sleep(60)

finally:
    client.disconnect()
