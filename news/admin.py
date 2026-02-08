from django.contrib import admin
from .models import News, Category, Contact

@admin.register(News)
class NewsAdmin(admin.ModelAdmin):
    list_display = ['title', 'slug', 'category', 'status', 'publish_time']
    prepopulated_fields = {"slug": ("title",)} # Bu juda muhim!

admin.site.register(Category)
admin.site.register(Contact)