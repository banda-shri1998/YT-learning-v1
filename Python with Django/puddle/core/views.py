from django.shortcuts import render

from item.models import Catergory, Item


# Create your views here.
def index(request):
    items = Item.objects.filter(is_sold=False)[0:6]
    categories = Catergory.objects.all()
    return render(
        request, "core/index.html", {"categories": categories, "items": items}
    )


def contact(req):
    return render(req, "core/contacts.html")
