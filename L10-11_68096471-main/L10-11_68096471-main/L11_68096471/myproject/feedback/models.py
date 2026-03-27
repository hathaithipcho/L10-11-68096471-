from django.db import models
created_date = models.DateTimeField(auto_now_add=True)
class Person(models.Model):
    name = models.CharField(max_length=100)
    age = models.IntegerField()
    address = models.TextField()