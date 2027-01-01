from django import forms

from .models import Marina, Yacht


class YachtFilterForm(forms.Form):
    marina = forms.ModelChoiceField(
        label="Departure marina",
        queryset=Marina.objects.order_by("name"),
        empty_label="All marinas",
        required=False,
    )
    start_date = forms.DateField(
        label="Check-in", required=False,
        widget=forms.DateInput(attrs={"type": "date"}, format="%Y-%m-%d"),
    )
    end_date = forms.DateField(
        label="Check-out", required=False,
        widget=forms.DateInput(attrs={"type": "date"}, format="%Y-%m-%d"),
    )
    guests = forms.IntegerField(min_value=1, required=False)
    yacht_type = forms.ChoiceField(
        choices=[("", "All yacht types")] + Yacht.YachtType.choices,
        required=False,
    )
    max_price = forms.DecimalField(
        label="Max € per day",
        min_value=0,
        max_digits=10,
        decimal_places=2,
        required=False,
    )
    cabins = forms.IntegerField(label="Min cabins", min_value=0, required=False)

    def clean(self):
        data = super().clean()
        # A malformed date already has its own field error.
        if "start_date" not in data or "end_date" not in data:
            return data

        start, end = data["start_date"], data["end_date"]
        if start and not end:
            self.add_error("end_date", "Choose a check-out date.")
        elif end and not start:
            self.add_error("start_date", "Choose a check-in date.")
        elif start and end and end <= start:
            self.add_error("end_date", "Check-out must be after check-in.")
        return data
