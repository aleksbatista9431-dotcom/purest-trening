from pydantic import BaseModel
from pydantic import BaseModel, Field

class User(BaseModel):
    id: int
    name: str
    is_active: bool = True

user = User(id="1", name="Anna")
print(user)
print(user.id, type(user.id))



# class Product(BaseModel):
#     title: str
#     price: float
#
# product = Product(title="Laptop", price="not_a_number")
# print(product.title)
# print(product.price)


class Book(BaseModel):
    title: str
    pages: int = Field(gt=0)

book = Book(title="My book", pages=0)
print(book.title)
print(book.pages)


