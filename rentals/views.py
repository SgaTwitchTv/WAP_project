from django.shortcuts import render

from .models import Marina, Yacht


def home(request):
    marinas = Marina.objects.order_by("name")

    context = {
        "marinas": marinas,
        "fleet": Yacht.objects.filter(is_active=True).select_related("marina").order_by("name")[:4],
    }

    return render(request, "rentals/home.html", context)
