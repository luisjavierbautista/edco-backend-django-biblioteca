from django.db import models

# Create your models here.
class Book(models.Model):
    title = models.CharField(max_length=200)
    author = models.CharField(max_length=100)
    isbn = models.CharField(max_length=13)
    editorial = models.CharField(max_length=100, null=True, blank=True)
    publication_date = models.DateField()
    pages = models.PositiveIntegerField()
    available = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.title + " ( " + self.author + " )"

    def to_dict(self):
        return {
            "id": self.id,
            "title": self.title,
            "author": self.author,
            "isbn": self.isbn,
            "publication_date": self.publication_date,
            "pages": self.pages,
            "available": self.available
        }


    class Meta:
        verbose_name = "Libro"
        verbose_name_plural = "Libros"
        ordering = ['title']