from app.shared.base_repository import BaseRepository

from .models import Student


class StudentRepository(BaseRepository):
    model = Student


student_repository = StudentRepository()