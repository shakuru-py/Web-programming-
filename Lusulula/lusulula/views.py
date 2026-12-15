from django.shortcuts import render

# Create your views here.
def index(request):
    return render(request, "lusulula_f/first-page.html")
