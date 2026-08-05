from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from database import get_db
from schemas import BookCreate, BookUpdate, BookResponse
import services

router = APIRouter(prefix="/books", tags=["Books"])


@router.get("/", response_model=list[BookResponse])
def get_books(db: Session = Depends(get_db)):
    return services.get_all_books(db)


@router.get("/{book_id}", response_model=BookResponse)
def get_book(book_id: int, db: Session = Depends(get_db)):
    book = services.get_book_by_id(db, book_id)

    if book is None:
        raise HTTPException(
            status_code=404,
            detail="Sách không tồn tại trong hệ thống"
        )

    return book


@router.post("/", response_model=BookResponse, status_code=201)
def create_book(book: BookCreate, db: Session = Depends(get_db)):
    return services.create_book(db, book)


@router.put("/{book_id}", response_model=BookResponse)
def update_book(
    book_id: int,
    book: BookUpdate,
    db: Session = Depends(get_db)
):
    updated_book = services.update_book(db, book_id, book)

    if updated_book is None:
        raise HTTPException(
            status_code=404,
            detail="Sách không tồn tại trong hệ thống"
        )

    return updated_book


@router.delete("/{book_id}")
def delete_book(
    book_id: int,
    db: Session = Depends(get_db)
):
    deleted = services.delete_book(db, book_id)

    if not deleted:
        raise HTTPException(
            status_code=404,
            detail="Sách không tồn tại trong hệ thống"
        )

    return {
        "message": f"Đã xóa thành công sách ID {book_id}"
    }