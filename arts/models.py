from django.db import models

# Create your models here.

class Category(models.Model):
    name = models.CharField(max_length=100)

    def __str__(self):
        return self.name
    
class Materials(models.Model):
    name = models.CharField(max_length=100)

    def __str__(self):
        return self.name

class Tags(models.Model):
    name = models.CharField(max_length=100)
    
    def __str__(self):
        return self.name

class Art(models.Model):
    title = models.CharField(max_length=255)
    image = models.ImageField(upload_to="arts", null=True, blank=True)
    description = models.TextField()
    year_of_creation = models.TextField(null=True, blank=True)
    author = models.CharField(max_length=225)
    category = models.ForeignKey(Category, on_delete=models.SET_NULL, null=True, blank=True)
    materials = models.ManyToManyField(Materials)
    tags = models.ManyToManyField(Tags)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.title