from fastapi import FastAPI

app = FastAPI()

# ... (đặt list books ở đây) ...

# API 1: Lấy sách còn có thể mượn (is_available == True)
@app.get("/books/available")
def get_available_books():
    # Lọc danh sách sách có trạng thái True
    return [book for book in books if book["is_available"] == True]

# API 2: Lấy sách đang được mượn (is_available == False)
@app.get("/books/borrowed")
def get_borrowed_books():
    # Lọc danh sách sách có trạng thái False
    return [book for book in books if book["is_available"] == False]