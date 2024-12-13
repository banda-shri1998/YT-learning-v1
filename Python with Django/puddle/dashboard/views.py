from django.shortcuts import get_object_or_404, render
from django.contrib.auth.decorators import login_required

# Create your views here.
from item.models import Item


@login_required
def index(req):
    items = Item.objects.filter(created_by=req.user)
    return render(
        req,'dashboard/index.html',
        {"items": items},
    )

