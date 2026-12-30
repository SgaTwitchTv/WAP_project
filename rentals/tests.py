from django.test import TestCase
from django.urls import reverse

from .models import Yacht


class EmptyHomepageTests(TestCase):
    def test_empty_sections(self):
        response = self.client.get(reverse("rentals:home"))
        self.assertContains(response, "No destinations are currently available.")
        self.assertContains(response, "No yachts are currently listed.")


class HomepageTests(TestCase):
    fixtures = ["fleet"]

    def test_active_fleet_and_marinas(self):
        Yacht.objects.filter(name="Natali").update(is_active=False)
        response = self.client.get(reverse("rentals:home"))
        self.assertNotContains(response, "Natali")
        self.assertContains(response, "Grace II")
        self.assertContains(response, "Marina Kornati")
        self.assertTemplateUsed(response, "rentals/includes/brand.html")

    def test_search_keeps_trip_details_and_local_anchors(self):
        marina_id = Yacht.objects.get(name="Natali").marina_id
        response = self.client.get(reverse("rentals:home"), {
            "marina": marina_id,
            "start_date": "2027-07-10",
            "end_date": "2027-07-17",
            "guests": 6,
        })
        self.assertContains(response, f'value="{marina_id}" selected')
        for value in ("2027-07-10", "2027-07-17", "6"):
            self.assertContains(response, f'value="{value}"')
        for section in ("fleet", "destinations", "about", "availability", "top"):
            self.assertContains(response, f'href="#{section}"')
            self.assertContains(response, f'id="{section}"')
