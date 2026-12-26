from langchain_text_splitters import RecursiveCharacterTextSplitter
from Prompts import test_prompt,prompt

splitter = RecursiveCharacterTextSplitter(

    chunk_size = 100,
    chunk_overlap = 20
)

def chunking(input:str):
    return splitter.split_text(input)

# print(type(chunking(prompt)))