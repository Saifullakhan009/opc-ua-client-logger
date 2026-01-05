from opcua import Server
import time
import random

# Create OPC UA Server
server = Server()
server.set_endpoint("opc.tcp://localhost:4840")

# Register namespace
uri = "http://dummy.opcua.server"
idx = server.register_namespace(uri)
print("Namespace index:", idx)

# Create object and variables
objects = server.get_objects_node()
dummy_obj = objects.add_object(idx, "DummyTags")

tags = []
for i in range(1, 11):
    tag = dummy_obj.add_variable(idx, f"Tag{i}", random.uniform(0, 100))
    tag.set_writable()
    tags.append(tag)

# Start server
server.start()
print("OPC UA Server started at opc.tcp://localhost:4840")

try:
    while True:
        for tag in tags:
            tag.set_value(random.uniform(0, 100))
        time.sleep(1)
finally:
    server.stop()
