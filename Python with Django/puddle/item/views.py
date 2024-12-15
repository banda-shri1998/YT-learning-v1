from doctest import debug
from django.db.models import Q
from django.shortcuts import get_object_or_404, redirect, render
from .models import Catergory, Item
from django.contrib.auth.decorators import login_required
from .forms import EditItemForm, NewItemForm


def items(request):
    query = request.GET.get("query", "")
    category_id = request.GET.get("category", 0)
    categories = Catergory.objects.all()
    items = Item.objects.filter(is_sold=False)
    if category_id:
        items = items.filter(category_id=category_id)

    if query:
        items = items.filter(Q(name__icontains=query) | Q(description__icontains=query))
    return render(
        request,
        "item/items.html",
        {
            "items": items,
            "query": query,
            "categories": categories,
            "categoryId": int(category_id),
        },
    )
    # else:
    #     return render(request, "item/items.html", {"item": items})


def detail(request, pk):
    item = get_object_or_404(Item, pk=pk)
    related_items = Item.objects.filter(category=item.category, is_sold=False).exclude(
        pk=pk
    )[0:3]
    return render(
        request, "item/detail.html", {"item": item, "related_items": related_items}
    )


@login_required
def new(req):
    if req.method == "POST":
        form = NewItemForm(req.POST, req.FILES)
        if form.is_valid():
            item = form.save(commit=False)
            item.created_by = req.user
            item.save()

            return redirect("item:detail", pk=item.id)
    form = NewItemForm()
    return render(req, "item/form.html", {"form": form, "title": "New Item"})


@login_required
def delete(req, pk):
    items = get_object_or_404(Item, pk=pk, created_by=req.user)
    items.delete()
    return redirect("dashboard:index")


# Create your views here.


@login_required
def edit(req, pk):
    item = get_object_or_404(Item, pk=pk, created_by=req.user)
    if req.method == "POST":
        form = EditItemForm(req.POST, req.FILES, instance=item)
        if form.is_valid():
            form.save()

            return redirect("item:detail", pk=pk)
    else:
        form = EditItemForm(instance=item)
    return render(req, "item/form.html", {"form": form, "title": "Edit Item"})
