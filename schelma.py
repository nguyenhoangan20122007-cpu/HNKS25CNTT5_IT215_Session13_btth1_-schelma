from pydantic import BaseModel

class BookCreate(BaseModel):
    title: str
    author:str
    category:str

class BookRepon(BaseModel):
    title:str
    author:str
    category:str