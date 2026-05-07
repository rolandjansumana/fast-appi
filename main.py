import asyncio
from typing import Dict

books: Dict[int, Dict] = {
    1: {"title": "Mathematics", "available": True},
    2: {"title": "Literature", "available": True}
}

lock = asyncio.Lock()

async def borrow_book(user_id: int, book_id: int) -> str:
    async with lock:
        await asyncio.sleep(1)

        if book_id not in books:
            return f"User {user_id}: Book not found"

        if not books[book_id]["available"]:
            return f"User {user_id}: Book not available"

        books[book_id]["available"] = False
        return f"User {user_id} borrowed {books[book_id]['title']}"

async def return_book(user_id: int, book_id: int) -> str:
    async with lock:
        await asyncio.sleep(1)

        if book_id not in books:
            return f"User {user_id}: Book not found"

        books[book_id]["available"] = True
        return f"User {user_id} returned {books[book_id]['title']}"

async def main():
    tasks = [
        borrow_book(1, 1),
        borrow_book(2, 1),
        return_book(1, 1)
    ]

    results = await asyncio.gather(*tasks)

    for r in results:
        print(r)

asyncio.run(main())