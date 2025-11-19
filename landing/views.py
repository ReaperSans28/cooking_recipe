from django.shortcuts import render, redirect

from landing.models import Item


# Create your views here.
def index(request):
    return render(request, "index.html")


def post_item(request):
    if request.method == 'POST':
        name = request.POST.get("name")
        description = request.POST.get("description")
        Item.objects.create(name=name, description=description)
        return redirect('index')
    return render(request, 'post.html')