from .models import Category

def get_categories(request):  # Funksiya nomi settings bilan bir xil bo'lsin!
    categories = Category.objects.all()
    return {
        'categories': categories
    }