import pytest

from bookstore.book import Book
from bookstore.book_repository import InMemoryBookRepository
from bookstore.services.book_filtering_service import BookFilterService
from bookstore.services.bookstore_service import BookStoreService


# TODO: Create a fixture that returns a BookService instance
@pytest.fixture
def create_book_service():
    """
    INSTRUCTIONS:
    - Create and return a BookService instance
    - Use InMemoryBookRepository for storage
    - Use default BookFilterService
    
    HINTS:
    repository = ...
    book_filter_service = ...
    return BookService(repository, book_filter_service)
    """
    repository = InMemoryBookRepository()
    book_filter_service = BookFilterService()
    return BookStoreService(repository, book_filter_service)


# TODO: Create a fixture that returns a sample book for testing
@pytest.fixture
def create_sample_book():
    """
    INSTRUCTIONS:
    - Create a Book instance with sample data
    - Use realistic values for title, author, genre, and price
    
    REQUIREMENTS:
    - Book should have valid, testable attributes
    """
    return Book(
        title="The Great Gatsby",
        author="F. Scott Fitzgerald",
        genre="Classic",
        price=15.99
    )



# INFO: For the following tests, use only the BookService instance created by the fixture
def test_add_book(create_book_service, create_sample_book):
    """
    TESTING OBJECTIVES:
    1. Create a book service using the fixture
    2. Create a sample book using the fixture
    3. Add the book to the service
    4. Verify:
       - Book has a non-None ID
       - Book attributes match the original book
    
    HINTS:
    - Use assertions to check book details
    - Verify ID is automatically assigned
    """
    # Your implementation here
    service = create_book_service
    added_book = service.add_book(create_sample_book)
    
    assert added_book.id is not None
    assert added_book.title == "The Great Gatsby"
    assert added_book.author == "F. Scott Fitzgerald"


def test_add_book_validation(create_book_service):
    """
    TESTING OBJECTIVES:
    1. Attempt to add a book with invalid data
    2. Verify appropriate exception is raised
    
    REQUIREMENTS:
    - Test scenarios like:
      * Book with empty title
      * Book with empty author
    
    HINTS:
    - Use pytest.raises() to check for exceptions
    """
    # Your implementation here
    service = create_book_service
    
    # Test empty title
    with pytest.raises(ValueError, match="Book must have a title and author"):
        invalid_book = Book(title="", author="Author", genre="Genre", price=10.0)
        service.add_book(invalid_book)
        
    # Test empty author
    with pytest.raises(ValueError, match="Book must have a title and author"):
        invalid_book = Book(title="Title", author="", genre="Genre", price=10.0)
        service.add_book(invalid_book)


# INFO: Here you should use @pytest.mark.parametrize to test multiple genres
@pytest.mark.parametrize("filter_genre, expected_count", [
    ("Sci-Fi", 2),
    ("sci-fi", 2),
    ("Fantasy", 1),
    ("Non-Fiction", 0)
])
def test_get_books_by_genre(create_book_service, filter_genre, expected_count):
    """Verifies filtering by genre is accurate and case-insensitive."""
    service = create_book_service
    service.add_book(Book("Dune", "Frank Herbert", "Sci-Fi", 20.0))
    service.add_book(Book("Foundation", "Isaac Asimov", "Sci-Fi", 15.0))
    service.add_book(Book("The Hobbit", "J.R.R. Tolkien", "Fantasy", 25.0))
    
    results = service.get_books(genre=filter_genre)
    assert len(results) == expected_count
    for book in results:
        assert book.genre.lower() == filter_genre.lower()


# INFO: Here you should use @pytest.mark.parametrize to test multiple price ranges
@pytest.mark.parametrize("min_p, max_p, expected_titles", [
    (10.0, 20.0, ["Cheap Book", "Mid Book"]),
    (25.0, None, ["Expensive Book"]),
    (None, 12.0, ["Cheap Book"]),
    (50.0, 100.0, [])
])
def test_price_range_filtering(create_book_service, min_p, max_p, expected_titles):
    """Verifies filtering books within specified price ranges."""
    service = create_book_service
    service.add_book(Book("Cheap Book", "A", "G", 10.0))
    service.add_book(Book("Mid Book", "B", "G", 20.0))
    service.add_book(Book("Expensive Book", "C", "G", 30.0))
    
    results = service.get_books(min_price=min_p, max_price=max_p)
    result_titles = [b.title for b in results]
    
    assert len(result_titles) == len(expected_titles)
    for title in expected_titles:
        assert title in result_titles


def test_update_book(create_book_service, create_sample_book):
    """Verifies updating specific attributes of a book."""
    service = create_book_service
    book = service.add_book(create_sample_book)
    
    updated_book = service.update_book(book.id, title="The New Gatsby", price=19.99)
    
    assert updated_book.title == "The New Gatsby"
    assert updated_book.price == 19.99
    assert updated_book.author == "F. Scott Fitzgerald"  # Remained unchanged

def test_remove_book(create_book_service, create_sample_book):
    """Verifies removal of a book and handling of non-existent books."""
    service = create_book_service
    book = service.add_book(create_sample_book)
    book_id = book.id
    
    # Successful removal
    removed = service.remove_book(book_id)
    assert removed is True
    assert service.get_book_by_id(book_id) is None
    
    # Removing non-existent book
    assert service.remove_book(999) is False