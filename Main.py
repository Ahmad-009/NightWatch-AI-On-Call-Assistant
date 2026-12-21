from Embedding_model import vectorization
from Prompts import test_prompt,prompt
from Chunking import chunking

chunks = chunking(prompt)
vectors_array = vectorization(chunks)
print(vectors_array)
