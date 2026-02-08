from django.shortcuts import render, get_object_or_404, redirect
from .models import News, Category, Contact
from django.contrib import messages

def homepage(request):
    categories = Category.objects.all()
    category_id = request.GET.get('category')
    
    # Bosh sahifada hammasini ko'rish uchun filter(status='published') ni olib tashladim
    news_list = News.objects.all()

    if category_id:
        news_list = news_list.filter(category_id=category_id)

    context = {
        'news_list': news_list,
        'categories': categories,
        'selected_category': int(category_id) if category_id else None
    }
    return render(request, 'home.html', context)

def news_detail(request, slug):
    # Bu yerda faqat slug orqali qidiramiz, statusni tekshirmaymiz (xato chiqmasligi uchun)
    news = get_object_or_404(News, slug=slug)
    categories = Category.objects.all()
    
    context = {
        'news': news,
        'categories': categories
    }
    return render(request, 'news_detail.html', context)

def contact_page(request):
    if request.method == "POST":
        name = request.POST.get('name')
        email = request.POST.get('email')
        message = request.POST.get('message')
        Contact.objects.create(name=name, email=email, message=message)
        messages.success(request, "Xabaringiz yuborildi!")
        return redirect('contact_page')
    
    categories = Category.objects.all()
    return render(request, 'contact.html', {'categories': categories})