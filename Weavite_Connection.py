import weaviate
from weaviate.classes.config import Property, DataType
from Embedding_model import vector

client = weaviate.connect_to_local(
    port = 9000
)

# print(client.collections.list_all())

# client.collections.create(
#     "Person",
#     properties=[
#         Property(name="Name", data_type=DataType.TEXT),
#         Property(name="Age", data_type=DataType.NUMBER)
#     ],
# )

new_object = client.collections.use("Person")

# uuid = new_object.data.insert(
#     properties = {
#         "Name": "Ahmad",
#         "Age": 25,
#     },
#     vector = vector
# )

# print(uuid)


