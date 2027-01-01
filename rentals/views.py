from django.shortcuts import render

from .forms import YachtFilterForm
from .models import Booking, Marina, Yacht


def home(request):
    marinas = Marina.objects.order_by("name")

    context = {
        "marinas": marinas,
        "fleet": Yacht.objects.filter(is_active=True).select_related("marina").order_by("name")[:4],
    }

    return render(request, "rentals/home.html", context)


def yacht_list(request):
    form = YachtFilterForm(request.GET)
    yachts = (
        Yacht.objects
        .filter(is_active=True)
        .select_related("marina")
        .order_by("name")
    )

    if form.is_valid():
        filters = form.cleaned_data
        if filters["marina"]:
            yachts = yachts.filter(marina=filters["marina"])
        if filters["guests"] is not None:
            yachts = yachts.filter(capacity__gte=filters["guests"])
        if filters["yacht_type"]:
            yachts = yachts.filter(yacht_type=filters["yacht_type"])
        if filters["max_price"] is not None:
            yachts = yachts.filter(daily_price__lte=filters["max_price"])
        if filters["cabins"] is not None:
            yachts = yachts.filter(cabins__gte=filters["cabins"])
        if filters["start_date"]:
            # Check-out is exclusive, so back-to-back trips are allowed.
            conflicts = Booking.objects.filter(
                status__in=[Booking.Status.PENDING, Booking.Status.CONFIRMED],
                start_date__lt=filters["end_date"],
                end_date__gt=filters["start_date"],
            )
            yachts = yachts.exclude(pk__in=conflicts.values("yacht_id"))
    else:
        yachts = yachts.none()

    context = {"yachts": yachts, "form": form}

    return render(request, "rentals/yacht_list.html", context)
