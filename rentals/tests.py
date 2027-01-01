from django.contrib.auth import get_user_model
from django.test import TestCase
from django.urls import reverse

from .models import Booking, Yacht


class EmptyFleetTests(TestCase):
    def test_empty_catalogue(self):
        response = self.client.get(reverse("rentals:yacht_list"))
        self.assertContains(response, "No yachts are currently listed.")
        self.assertContains(response, "Back to home")
        self.assertNotContains(response, "Show all yachts")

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
        catalogue_url = reverse("rentals:yacht_list")
        self.assertContains(response, f'action="{catalogue_url}"')
        self.assertContains(response, f'href="{catalogue_url}" class="hero-button"')
        self.assertContains(response, 'id="fleet"')
        for section in ("destinations", "about", "availability", "top"):
            self.assertContains(response, f'href="#{section}"')
            self.assertContains(response, f'id="{section}"')


class CatalogueTests(TestCase):
    fixtures = ["fleet"]

    def setUp(self):
        self.url = reverse("rentals:yacht_list")

    def test_catalogue_links_back_to_homepage_sections(self):
        response = self.client.get(self.url)
        home = reverse("rentals:home")
        for section in ("destinations", "about", "availability"):
            self.assertContains(response, f'href="{home}#{section}"')

    def test_combined_search_and_clear(self):
        yacht = Yacht.objects.get(name="Natali")
        response = self.client.get(self.url, {
            "marina": yacht.marina_id, "guests": 8, "cabins": 3,
            "max_price": "440.00", "yacht_type": "sailing",
            "start_date": "2030-07-10", "end_date": "2030-07-15",
        })
        self.assertEqual(list(response.context["yachts"]), [yacht])
        self.assertContains(
            response, '<p class="catalogue-count"><span>01</span> yacht found</p>', html=True,
        )
        self.assertContains(response, f'href="{self.url}" class="filter-clear"')
        cleared = self.client.get(self.url)
        self.assertContains(
            cleared, '<p class="catalogue-count"><span>04</span> yachts found</p>', html=True,
        )

    def test_unfiltered_catalogue_only_lists_active_yachts(self):
        Yacht.objects.filter(name="Natali").update(is_active=False)
        response = self.client.get(self.url)
        self.assertNotContains(response, "Natali")
        self.assertEqual(len(response.context["yachts"]), 3)

    def test_card_image_specs_and_price(self):
        response = self.client.get(self.url, {"yacht_type": "motor"})
        self.assertContains(response, 'class="yacht-card"', count=1)
        self.assertContains(response, 'alt="Illustration of Grace II"')
        self.assertContains(response, "6 guests")
        self.assertContains(response, "3 cabins")
        self.assertContains(response, "13.55 m")
        self.assertContains(response, "€1,788.57")
        self.assertContains(response, "Marina Kaštela")

    def test_card_handles_missing_specs_and_zero_cabins(self):
        Yacht.objects.filter(name="Natali").update(
            image="", yacht_type="", length=None, cabins=0, capacity=1,
        )
        response = self.client.get(self.url, {"max_price": 500})
        self.assertContains(response, "Image coming soon")
        self.assertContains(response, "0 cabins")
        self.assertContains(response, "<li>1 guest</li>")
        self.assertNotContains(response, "None")
        self.assertNotContains(response, 'class="yacht-card-type"')

    def test_marina_and_guests_together(self):
        marina = Yacht.objects.get(name="Grace II").marina_id
        response = self.client.get(self.url, {"marina": marina, "guests": 8})
        self.assertContains(response, "Shadow of the wind")
        self.assertEqual(len(response.context["yachts"]), 1)
        self.assertContains(response, f'value="{marina}" selected')
        self.assertContains(response, 'value="8"')

    def test_type_and_inclusive_limits(self):
        cases = [
            ({"yacht_type": "motor"}, ["Grace II"]),
            ({"guests": 10}, ["Marion", "Shadow of the wind"]),
            ({"cabins": 4}, ["Marion", "Shadow of the wind"]),
            ({"max_price": "625.71"}, ["Marion", "Natali"]),
        ]
        for params, expected in cases:
            with self.subTest(params=params):
                response = self.client.get(self.url, params)
                self.assertEqual([y.name for y in response.context["yachts"]], expected)

    def test_zero_budget_and_blank_filters(self):
        response = self.client.get(self.url, {"max_price": "0"})
        self.assertContains(response, "No yachts match these filters")
        self.assertContains(response, "Show all yachts")
        response = self.client.get(self.url, {"max_price": "", "guests": ""})
        self.assertEqual(len(response.context["yachts"]), 4)

    def test_invalid_filters_show_errors_without_results(self):
        invalid = {
            "marina": "unknown", "yacht_type": "invalid", "guests": 0,
            "max_price": "4.123", "cabins": -1,
        }
        response = self.client.get(self.url, invalid)
        self.assertEqual(set(response.context["form"].errors), set(invalid))
        self.assertContains(response, "Correct the highlighted filters")
        self.assertContains(response, 'href="#filters"')
        self.assertNotContains(response, 'class="yacht-card"')


class AvailabilityTests(TestCase):
    fixtures = ["fleet"]

    @classmethod
    def setUpTestData(cls):
        cls.booking = Booking.objects.create(
            user=get_user_model().objects.create_user(username="skipper"),
            yacht=Yacht.objects.get(name="Natali"),
            start_date="2030-07-10", end_date="2030-07-15",
            passengers=4, total_price=2200, status=Booking.Status.CONFIRMED,
        )

    def search(self, start, end, **filters):
        return self.client.get(reverse("rentals:yacht_list"), {
            "start_date": start, "end_date": end, **filters,
        })

    def test_overlap_excludes_only_the_booked_yacht(self):
        for start, end in [(8, 11), (11, 14), (14, 17), (8, 17), (10, 15)]:
            with self.subTest(start=start, end=end):
                response = self.search(f"2030-07-{start:02}", f"2030-07-{end:02}")
                self.assertNotContains(response, "Natali")
                self.assertEqual(len(response.context["yachts"]), 3)

    def test_adjacent_trips_and_blank_dates(self):
        for start, end in [("2030-07-08", "2030-07-10"),
                           ("2030-07-15", "2030-07-17"), ("", "")]:
            with self.subTest(start=start, end=end):
                self.assertContains(self.search(start, end), "Natali")

    def test_only_pending_and_confirmed_block_dates(self):
        for status in Booking.Status:
            with self.subTest(status=status):
                Booking.objects.filter(pk=self.booking.pk).update(status=status)
                response = self.search("2030-07-10", "2030-07-15")
                if status in (Booking.Status.PENDING, Booking.Status.CONFIRMED):
                    self.assertNotContains(response, "Natali")
                else:
                    self.assertContains(response, "Natali")

    def test_date_search_preserves_values_and_combines_with_price(self):
        response = self.search("2030-07-11", "2030-07-13", max_price=500)
        self.assertContains(response, 'value="2030-07-11"')
        self.assertContains(response, 'value="2030-07-13"')
        self.assertContains(response, "No yachts match these filters")

    def test_invalid_dates_show_field_errors(self):
        day = "2030-07-10"
        for start, end, field in [
            ("", day, "start_date"), (day, "", "end_date"),
            (day, day, "end_date"), (day, "2030-07-09", "end_date"),
            ("2030-02-30", day, "start_date"),
        ]:
            with self.subTest(start=start, end=end):
                response = self.search(start, end)
                self.assertIn(field, response.context["form"].errors)
                self.assertNotContains(response, 'class="yacht-card"')
