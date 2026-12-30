from django.shortcuts import render

from .models import Marina

def home(request):
    # Basically here we SQL * from rentals_marina and order by name ascening
    marinas = Marina.objects.all().order_by("name")

    context = {
        "marinas": marinas,
    }

    return render(request, "rentals/home.html", context)