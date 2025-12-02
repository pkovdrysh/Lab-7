from django.http import HttpResponse
from .models import CarsBrand, CarsInfo
from django.shortcuts import render
from .models import CarsInfo


def cars_page(request):
    cars = CarsInfo.objects.all()
    return render(request, "cars_list.html", {"cars": cars})


def install_demo_data(request):
    output = []

    # --- DEMO DATA ---
    brands_data = [
        {"BRAND_NAME": "Toyota", "BRAND_COUNTRY": "Japan", "BRAND_RATING": 9},
        {"BRAND_NAME": "Ford", "BRAND_COUNTRY": "USA", "BRAND_RATING": 8},
        {"BRAND_NAME": "BMW", "BRAND_COUNTRY": "Germany", "BRAND_RATING": 9}
    ]

    cars_data = [
        {"CAR_NAME": "Corolla", "CAR_MODEL": "2023", "CAR_PRICE": 20000, "CAR_BRAND": "Toyota"},
        {"CAR_NAME": "Mustang", "CAR_MODEL": "2022", "CAR_PRICE": 35000, "CAR_BRAND": "Ford"},
        {"CAR_NAME": "X5", "CAR_MODEL": "2023", "CAR_PRICE": 60000, "CAR_BRAND": "BMW"}
    ]

    # --- CREATE BRANDS (avoid duplicates) ---
    for brand in brands_data:
        obj, created = CarsBrand.objects.get_or_create(
            BRAND_NAME=brand["BRAND_NAME"],
            defaults={
                "BRAND_COUNTRY": brand["BRAND_COUNTRY"],
                "BRAND_RATING": brand["BRAND_RATING"],
            }
        )
        if created:
            output.append(f"✔ Створено бренд: {obj.BRAND_NAME}")
        else:
            output.append(f"⏩ Пропущено бренд (вже існує): {obj.BRAND_NAME}")

    # --- CREATE CARS (avoid duplicates) ---
    for car in cars_data:
        brand_obj = CarsBrand.objects.get(BRAND_NAME=car["CAR_BRAND"])

        obj, created = CarsInfo.objects.get_or_create(
            CAR_NAME=car["CAR_NAME"],
            CAR_MODEL=car["CAR_MODEL"],
            defaults={
                "CAR_PRICE": car["CAR_PRICE"],
                "CAR_BRAND": brand_obj,
            }
        )

        if created:
            output.append(f"✔ Створено авто: {obj.CAR_NAME} {obj.CAR_MODEL}")
        else:
            output.append(f"⏩ Пропущено авто (вже існує): {obj.CAR_NAME} {obj.CAR_MODEL}")

    return HttpResponse("<br>".join(output))
