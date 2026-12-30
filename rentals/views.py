from django.shortcuts import render

# Lets create our first view
def home(request):
    return render(request, "rentals/home.html")