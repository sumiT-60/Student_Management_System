# exceptions.py

class StudentError(Exception):
    """Base class for all student related exceptions."""
    pass


class DuplicateStudentError(StudentError):
    """Raised when student ID already exists."""
    pass


class StudentNotFoundError(StudentError):
    """Raised when student ID is not found."""
    pass


class InvalidAgeError(StudentError):
    """Raised when age is invalid."""
    pass


class InvalidMarksError(StudentError):
    """Raised when marks are invalid."""
    pass