from .models import CarMake, CarModel

CARS = [
    ("NISSAN", "Japanese technology", [
        ("Pathfinder", "SUV"), ("Qashqai", "SUV"), ("XTRAIL", "SUV")]),
    ("Mercedes", "German technology", [
        ("A-Class", "SUV"), ("C-Class", "SUV"), ("E-Class", "SUV")]),
    ("Audi", "German technology", [
        ("A4", "SUV"), ("A5", "SUV"), ("A6", "SUV")]),
    ("Kia", "Korean technology", [
        ("Sorrento", "SUV"), ("Carnival", "SUV"), ("Cerato", "SEDAN")]),
    ("Toyota", "Japanese technology", [
        ("Corolla", "SEDAN"), ("Camry", "SEDAN"), ("Kluger", "SUV")]),
]


def initiate():
    for make_name, description, models in CARS:
        make, _ = CarMake.objects.get_or_create(
            name=make_name, defaults={"description": description})
        for model_name, car_type in models:
            CarModel.objects.get_or_create(
                car_make=make, name=model_name,
                defaults={"type": car_type, "year": 2023})
