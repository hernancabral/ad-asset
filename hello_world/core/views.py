import json

from django.http import JsonResponse, HttpResponseNotAllowed
from django.shortcuts import render
from django.views.decorators.csrf import csrf_exempt

ASSETS = [
    {
        "name": "Bitcoin",
        "ticker": "BTC",
        "supply": 21000000,
        "price": 30000.0,
        "data": {
            "market": "crypto",
        },
    }
]

def index(request):
    context = {
        "title": "Django example",
    }
    return render(request, "index.html", context)


@csrf_exempt
def asset(request):
    if request.method == "GET":
        return JsonResponse(ASSETS, safe=False)

    if request.method == "POST":
        try:
            payload = json.loads(request.body.decode("utf-8") or "{}")
        except json.JSONDecodeError:
            return JsonResponse({"error": "Invalid JSON."}, status=400)

        required_fields = ["name", "ticker", "supply", "price"]
        missing_fields = [field for field in required_fields if field not in payload]
        if missing_fields:
            return JsonResponse(
                {"error": f"Missing fields: {', '.join(missing_fields)}."},
                status=400,
            )

        data_field = payload.get("data", {})
        if not isinstance(data_field, dict):
            return JsonResponse({"error": "data must be a JSON object."}, status=400)

        try:
            new_asset = {
                "name": str(payload["name"]),
                "ticker": str(payload["ticker"]),
                "supply": int(payload["supply"]),
                "price": float(payload["price"]),
                "data": data_field,
            }
        except (ValueError, TypeError):
            return JsonResponse({"error": "Invalid field types."}, status=400)

        ASSETS.append(new_asset)
        return JsonResponse(new_asset, status=201)

    return HttpResponseNotAllowed(["GET", "POST"])
