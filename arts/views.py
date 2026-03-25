from django.shortcuts import render, redirect
from django.http import HttpResponse
from django.db.models import Q
from django.contrib.auth.decorators import login_required

from arts.models import Art
from arts.forms import CreateForm, SearchForm
# Create your views here.


def home(request):
    if request.method == "GET":
        return render(request, 'home.html')
    
def list_Arts(request):
    
    if request.method == "GET":
        all_art = Art.objects.all()
        form = SearchForm(request.GET)

        if not form.is_valid():
            return HttpResponse("Не существующий параметр!")
        
        search = form.cleaned_data.get('search', None)
        category = form.cleaned_data.get('category', None)
        materials = form.cleaned_data.get('materials', None)
        tags = form.cleaned_data.get('tags', None)

        if search:
            all_art = all_art.filter(Q(title__icontains=search) | Q(description__icontains=search))

        if category:
            all_art = all_art.filter(category=category)

        if materials:
            all_art = all_art.filter(materials__in=materials).distinct()

        if tags:
            all_art = all_art.filter(tags__in=tags).distinct()


        limit = 3
        page = int(request.GET.get("page", 1))
        max_page = all_art.count() // limit + 1
        list_pages = range(1, max_page + 1)
        start = (page - 1) * limit
        end = page * limit
        all_art = all_art[start:end]


        return render(request=request, 
                      template_name="arts/list_arts.html", 
                      context={"arts": all_art, "form": form, "list_pages": list_pages})


def detail_list(request, id):
    if request.method == "GET":
        list_Art = Art.objects.get(id=id)
        return render(request=request, template_name="arts/detail_list.html", context={"list_Art": list_Art})

@login_required(login_url="/users/sign-in/")
def create_art(request):
    if request.method == "POST":
        form = CreateForm(request.POST, request.FILES)

        if not form.is_valid():
            return HttpResponse("Error data")
        
        title = form.cleaned_data.get("title")
        image = form.cleaned_data.get("image")

        description = form.cleaned_data.get("description")
        year_of_creation = form.cleaned_data.get("year_of-creation")

        author = form.cleaned_data.get("author")
        category = form.cleaned_data.get("category")
        materials = form.cleaned_data.get("materials")
        tags = form.cleaned_data.get("tags")

        art = Art.objects.create(title=title,
                            image=image,
                            description=description,
                            year_of_creation=year_of_creation,
                            author=author,
                            category=category
        )
        if materials:
            art.materials.set(materials)
        if tags:
            art.tags.set(tags)

        return redirect(f"/arts/")
    elif request.method == "GET":
        form = CreateForm()
        return render(request=request, template_name="arts/create_art.html", context={"form": form})
    

    