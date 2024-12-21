from urllib import response
from django.shortcuts import redirect, render

from item.models import Catergory, Item
from .forms import SignUpForm
from django.contrib.auth import logout
from django.contrib.auth.decorators import login_required


# Create your views here.
def index(request):
    items = Item.objects.filter(is_sold=False)[0:6]
    categories = Catergory.objects.all()
    return render(
        request, "core/index.html", {"categories": categories, "items": items}
    )


def contact(req):
    return render(req, "core/contacts.html")


def signup(request):
    if request.method == "POST":
        form = SignUpForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("/login/")
    else:
        form = SignUpForm()
    return render(request, "core/signup.html", {"form": form})


# @login_required
def customer_logout(request):
    logout(request)
    response = redirect("core:index")
    response.delete_cookie("sessionid")
    return response
