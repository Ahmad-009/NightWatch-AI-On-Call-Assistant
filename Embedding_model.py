from sentence_transformers import SentenceTransformer
from Chunking import chunking
from Prompts import info

model = SentenceTransformer("Qwen/Qwen3-Embedding-0.6B")

chunks = chunking(info)
vectored_array = []

def vectorization_simple(prompt):
    return model.encode(prompt)

def vectorization(chunks:list):
    for i in chunks:
        vectored_array.append(model.encode(i))
    return vectored_array

vectorization(chunks)
