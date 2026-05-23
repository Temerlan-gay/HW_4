from fastapi import FastAPI, Request, Form
from fastapi.responses import HTMLResponse, RedirectResponse
from fastapi.templating import Jinja2Templates
from starlette.status import HTTP_404_NOT_FOUND

app = FastAPI()

templates = Jinja2Templates(directory="templates")

books = [
    {
        "id": 1,
        "title": "Harry Potter",
        "author": "Rowling",
        "year": 2001,
        "total_pages": 500,
        "genre": "Fantasy"
    },
    {
        "id": 2,
        "title": "Sherlock Holmes",
        "author": "Conan Doyle",
        "year": 1892,
        "total_pages": 350,
        "genre": "Detective"
    }
]


@app.get("/books", response_class=HTMLResponse)
async def get_books(request: Request, page: int = 1):
    limit = 10
    start = (page - 1) * limit
    end = start + limit

    paginated_books = books[start:end]

    has_next = end < len(books)
    has_prev = page > 1

    return templates.TemplateResponse(
        "books/index.html",
        {
            "request": request,
            "books": paginated_books,
            "page": page,
            "has_next": has_next,
            "has_prev": has_prev
        }
    )


@app.get("/books/{id}", response_class=HTMLResponse)
async def get_book(request: Request, id: int):
    for book in books:
        if book["id"] == id:
            return templates.TemplateResponse(
                "books/detail.html",
                {
                    "request": request,
                    "book": book
                }
            )

    return HTMLResponse(
        content="Not Found",
        status_code=HTTP_404_NOT_FOUND
    )


@app.get("/books/new", response_class=HTMLResponse)
async def new_book_form(request: Request):
    return templates.TemplateResponse(
        "books/new.html",
        {
            "request": request
        }
    )


@app.post("/books")
async def create_book(
    title: str = Form(...),
    author: str = Form(...),
    year: int = Form(...),
    total_pages: int = Form(...),
    genre: str = Form(...)
):
    new_book = {
        "id": len(books) + 1,
        "title": title,
        "author": author,
        "year": year,
        "total_pages": total_pages,
        "genre": genre
    }

    books.append(new_book)

    return RedirectResponse(
        url="/books",
        status_code=303
    )