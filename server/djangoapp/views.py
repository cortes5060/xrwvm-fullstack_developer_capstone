import json
import logging

from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt

from .models import CarMake, CarModel
from .populate import initiate
from .restapis import analyze_review_sentiments, get_request, post_review

logger = logging.getLogger(__name__)


@csrf_exempt
def login_user(request):
    data = json.loads(request.body)
    username = data['userName']
    password = data['password']
    user = authenticate(username=username, password=password)
    data = {"userName": username}
    if user is not None:
        login(request, user)
        data = {"userName": username, "status": "Authenticated"}
    return JsonResponse(data)


def logout_request(request):
    logout(request)
    return JsonResponse({"userName": ""})


@csrf_exempt
def registration(request):
    data = json.loads(request.body)
    username = data['userName']
    if User.objects.filter(username=username).exists():
        return JsonResponse(
            {"userName": username, "error": "Already Registered"})
    user = User.objects.create_user(
        username=username,
        password=data['password'],
        first_name=data['firstName'],
        last_name=data['lastName'],
        email=data['email'])
    login(request, user)
    return JsonResponse({"userName": username, "status": "Authenticated"})


def get_cars(request):
    if not CarMake.objects.exists():
        initiate()
    cars = [
        {"CarModel": car.name, "CarMake": car.car_make.name}
        for car in CarModel.objects.select_related('car_make')
    ]
    return JsonResponse({"CarModels": cars})


def get_dealerships(request, state="All"):
    endpoint = "/fetchDealers"
    if state != "All":
        endpoint += "/" + state
    dealers = get_request(endpoint)
    if dealers is None:
        return JsonResponse({"status": 502, "message": "Service unavailable"})
    return JsonResponse({"status": 200, "dealers": dealers})


def get_dealer_details(request, dealer_id):
    dealer = get_request("/fetchDealer/" + str(dealer_id))
    if dealer is None:
        return JsonResponse({"status": 502, "message": "Service unavailable"})
    return JsonResponse({"status": 200, "dealer": dealer})


def get_dealer_reviews(request, dealer_id):
    reviews = get_request("/fetchReviews/dealer/" + str(dealer_id))
    if reviews is None:
        return JsonResponse({"status": 502, "message": "Service unavailable"})
    for review in reviews:
        result = analyze_review_sentiments(review['review'])
        review['sentiment'] = result['sentiment'] if result else "neutral"
    return JsonResponse({"status": 200, "reviews": reviews})


@csrf_exempt
def add_review(request):
    if not request.user.is_authenticated:
        return JsonResponse({"status": 403, "message": "Unauthorized"})
    if post_review(json.loads(request.body)) is None:
        return JsonResponse(
            {"status": 502, "message": "Error in posting review"})
    return JsonResponse({"status": 200})
