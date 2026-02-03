from session import Connection
from main import Products
from pydantic import BaseModel

class SampleDTO(BaseModel):
    Name: str
    Amount: int

connect = Connection(sql_type='SQLite', db_name='mydb')
engine = connect.engine
session = connect.session

for row in session.query(Products).all():
    pydantic_obj = SampleDTO.model_validate(row, from_attributes=True)
    print(pydantic_obj.model_dump_json())