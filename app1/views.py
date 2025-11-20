from django.shortcuts import render, redirect
from app1.models import News, Category
from app1.forms import NewsForm


def index(request):
    news = News.objects.all()
    cats = Category.objects.all()
    context = {
        'news': news,
        'cats': cats,
        'title': 'NBC News'
    }
    return render(request, 'index.html', context)

def add_news(request):
    if request.method == "POST":
        form = NewsForm(request.POST, request.FILES)
        if form.is_valid():
            News.objects.create(
                title=form.cleaned_data['title'],
                context=form.cleaned_data['context'],
                category=Category.objects.get(title=form.cleaned_data['category']),
                photo=request.FILES.get('photo'),
            )
            return redirect('home')
    else:
        form = NewsForm()

    return render(request, 'add_news.html', {'form': form})
