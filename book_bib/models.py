from django.db import models

class Book(models.Model):
    book_name = models.CharField(max_length=100)
    author = models.CharField(max_length=100)
    publication_date = models.DateField()
    image = models.ImageField(upload_to='images/', blank=True, null=True)
    pages =models.IntegerField()
    reyting = models.FloatField()
    category = models.ForeignKey('Category', on_delete=models.CASCADE)


class Category(models.Model):
    category_name = models.CharField(max_length=100)
    description = models.TextField(blank=True, null=True)

    def __str__(self):
        return self.category_name

