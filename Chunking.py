from langchain_text_splitters import RecursiveCharacterTextSplitter
from Prompts import test_prompt

splitter = RecursiveCharacterTextSplitter(

    chunk_size = 500,
    chunk_overlap = 100
)

def chunking(input:str):
    return splitter.split_text(input)