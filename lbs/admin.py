from django.contrib import admin
from . import models

# Register your models here.
class BooksAdmin(admin.ModelAdmin):
    list_filter = ('availability', 'author')
    search_fields = ('title', 'author')
    list_display = ('title', 'author', 'availability')
admin.site.register(models.Books, BooksAdmin)
    
