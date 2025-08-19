from django.db import models

# Create your models here.
class Books(models.Model):
    title = models.CharField(max_length=150)
    author = models.CharField(max_length=150)
    availability = models.CharField(choices=[ ('Available', 'available'), ('Borrowed', 'borrowed')])
    image = models.ImageField (upload_to='images/', blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    def __str__ (self):
        return self.title