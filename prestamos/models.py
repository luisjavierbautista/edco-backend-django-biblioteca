from django.db import models
from libros.models import Book
from usuarios.models import User

# Create your models here.
class BookLending(models.Model):
    book = models.ForeignKey(Book, on_delete=models.CASCADE)
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    loan_date = models.DateTimeField(auto_now_add=True)
    return_date = models.DateTimeField(null=True, blank=True)

    def __str__(self):
        return f"{self.book.title} - {self.user.name}: {self.loan_date} - {self.return_date}"