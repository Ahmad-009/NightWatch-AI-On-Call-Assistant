import weaviate
from weaviate.classes.config import Property, DataType
# from Embedding_model import vector
from weaviate.classes.query import MetadataQuery
from Main import prompt_vector_array
from Embedding_model import vectored_array,chunks

client = weaviate.connect_to_local(
    port = 9000
)


# client.collections.create(
#     "Person",
#     properties=[
#         Property(name="Name", data_type=DataType.TEXT),
#         Property(name="Age", data_type=DataType.NUMBER)
#     ],
# )

# new_object = client.collections.use("Chat")

# print(uuid)

# client.collections.delete(
#     "Person"
# )

# client.collections.create(
#     "Chat",
#     properties=[
#         Property(name="Text", data_type=DataType.TEXT)
#     ],
# )
# print(client.collections.list_all())




#Vector Search NearText

collection_being_used = client.collections.use("Chat")


# collection_being_used.config.add_property(
#     Property(name="Text", data_type=DataType.TEXT)
# )
for i in range(0,len(vectored_array) - 1):
    uuid = collection_being_used.data.insert(
        properties = {
            "Name": "Ahmad",
            "Age": 25,
            "Text":chunks[i]
        },
        vector = vectored_array[i]
    )

response = collection_being_used.query.near_vector(
    near_vector=prompt_vector_array,
    limit=2,
    return_metadata=MetadataQuery(distance=True)
)
# for i in response.objects:
#     print(i.properties)
#     print(i.metadata.distance)

# for item in collection_being_used.iterator():
#     print(item.uuid, item.properties)

client.close()