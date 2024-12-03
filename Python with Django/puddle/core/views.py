from django.shortcuts import render

# Create your views here.
def index(request):
  return render(request,'core/index.html')

def contact(req):
  return render(req,'core/contacts.html')
