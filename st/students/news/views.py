from django.http import HttpRequest
from django.shortcuts import render, get_object_or_404, redirect

from .models import Category, News, Comment
from .forms import NewsForm

# Create your views here.


def all_news(request):
    categories = Category.objects.all()
    newses = News.objects.filter(published=True)
    context = {
        "categories": categories,
        "newses": newses,
        "title": "Yangiliklar",
    }
    return render(request, "news/index.html", context)


def news_by_category(request, category_id: int):
    categories = Category.objects.all()
    category = get_object_or_404(Category, pk=category_id)
    newses = News.objects.filter(category=category, published=True)
    context = {
        "categories": categories,
        "newses": newses,
        "title": category.name,
    }
    return render(request, "news/index.html", context)


def news_detail(request, pk: int):
    categories = Category.objects.all()
    news = get_object_or_404(News, pk=pk, published=True)

    news.views += 1
    news.save()

    context = {
        "categories": categories,
        "news": news,
        "title": news.title
    }
    return render(request, "news/detail.html", context)


def add_news(request: HttpRequest):
    if request.user.is_staff:
        if request.method == "POST":
            form = NewsForm(data=request.POST, files=request.FILES)
            if form.is_valid():
                news = form.save()
                return redirect("news_detail", news.pk)
        else:
            form = NewsForm()

        context = {
            "form": form,
            "title": "Maqola qo'shish"
        }
        return render(request, "news/add_news.html", context)
    else:
        return render(request, "404.html")