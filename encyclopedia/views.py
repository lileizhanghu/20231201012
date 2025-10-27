from django.shortcuts import render, get_object_or_404, redirect
from .models import Article, Category
from django.http import HttpResponseRedirect
from django.urls import reverse

# Create your views here.

def article_list(request):
    """词条列表页"""
    articles = Article.objects.all()
    categories = Category.objects.all()
    
    # 处理分类筛选
    category_id = request.GET.get('category')
    if category_id:
        articles = articles.filter(category_id=category_id)
    
    return render(request, 'encyclopedia/article_list.html', {
        'articles': articles,
        'categories': categories,
        'selected_category': category_id
    })

def article_detail(request, article_id):
    """词条详情页"""
    article = get_object_or_404(Article, pk=article_id)
    
    # 增加浏览量
    article.views += 1
    article.save()
    
    return render(request, 'encyclopedia/article_detail.html', {'article': article})

def article_create(request):
    """创建词条页"""
    if request.method == 'POST':
        title = request.POST.get('title')
        content = request.POST.get('content')
        category_id = request.POST.get('category')
        
        category = None
        if category_id:
            category = get_object_or_404(Category, pk=category_id)
        
        article = Article.objects.create(
            title=title,
            content=content,
            category=category
        )
        
        return redirect('article_detail', article_id=article.id)
    
    categories = Category.objects.all()
    return render(request, 'encyclopedia/article_form.html', {'categories': categories})

def article_edit(request, article_id):
    """编辑词条页"""
    article = get_object_or_404(Article, pk=article_id)
    
    if request.method == 'POST':
        article.title = request.POST.get('title')
        article.content = request.POST.get('content')
        category_id = request.POST.get('category')
        
        article.category = None
        if category_id:
            article.category = get_object_or_404(Category, pk=category_id)
        
        article.save()
        return redirect('article_detail', article_id=article.id)
    
    categories = Category.objects.all()
    return render(request, 'encyclopedia/article_form.html', {
        'article': article,
        'categories': categories
    })

def article_delete(request, article_id):
    """删除词条"""
    article = get_object_or_404(Article, pk=article_id)
    if request.method == 'POST':
        article.delete()
        return redirect('article_list')
    return render(request, 'encyclopedia/article_confirm_delete.html', {'article': article})
