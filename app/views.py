from django.http import HttpResponse
from django.shortcuts import render
from .models import Painting
from .forms import PaintingForm


def index(request):
    return render(request, "index.html")

def register(request):
    if request.method == "POST":
        form = PaintingForm(request.POST)
        if form.is_valid():
            form.save()  
    else:
        form = PaintingForm()
    return render(request, "register.html", {'form': form})

from django.db.models import Q

def painting_page(request):
    search_query = request.GET.get('search', '')

    if search_query:
        paintings = Painting.objects.filter(
            Q(Name__icontains=search_query) |
            Q(Description__icontains=search_query)
        )
    else:
        paintings = Painting.objects.all()

    return render(
        request,
        "paintings.html",
        context={
            'paintings': paintings,
            'nb_paintings': len(paintings),
            'search': search_query
        }
    )

def one_painting_page(request, id): 
    one_painting = Painting.objects.get(id=id)
    return render(request, "one_painting.html", context={'one_painting': one_painting})


from django.shortcuts import render, get_object_or_404
from .models import Painting

def detail(request, id):
    painting = get_object_or_404(Painting, id=id)
    return render(request, "detail.html", {"painting": painting})