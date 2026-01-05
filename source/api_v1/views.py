import json
from decimal import Decimal

from django.http import HttpResponse, HttpResponseNotAllowed, JsonResponse, HttpResponseBadRequest
from django.views import View
from django.views.decorators.csrf import ensure_csrf_cookie
from django.views.generic import TemplateView


@ensure_csrf_cookie
def get_token_view(request, *args, **kwargs):
    if request.method == 'GET':
        return HttpResponse()
    return HttpResponseNotAllowed('Only GET request are allowed')


def add(request, *args, **kwargs):
    if not request.body:
        return JsonResponse({'error': 'Enter something'}, status=400)
    try:
        answer = json.loads(request.body)
        num = answer[0]
        return JsonResponse({'answer': float(num['A']) + float(num['B'])}, status=200)
    except (KeyError, ValueError, TypeError):
        return JsonResponse({'error': 'Enter numbers'}, status=400)


def subtract(request, *args, **kwargs):
    if not request.body:
        return JsonResponse({'error': 'Enter something'}, status=400)
    try:
        answer = json.loads(request.body)
        return JsonResponse({'answer': float(answer['A']) - float(answer['B'])}, status=200)
    except (KeyError, ValueError, TypeError):
        return JsonResponse({'error': 'Enter numbers'}, status=400)


def multiply(request, *args, **kwargs):
    if not request.body:
        return JsonResponse({'error': 'Enter something'}, status=400)
    try:
        answer = json.loads(request.body)
        return JsonResponse({'answer': float(answer['A']) * float(answer['B'])}, status=200)
    except (KeyError, ValueError, TypeError):
        return JsonResponse({'error': 'Enter numbers'}, status=400)


def divide(request, *args, **kwargs):
    if not request.body:
        return JsonResponse({'error': 'Enter something'}, status=400)
    try:
        answer = json.loads(request.body)
        a = float(answer["A"])
        b = float(answer["B"])
    except (KeyError, ValueError, TypeError):
        return JsonResponse({'error': 'Enter numbers'}, status=400)

    if b == 0:
        return JsonResponse({'error': 'Division by zero!'}, status=400)
    return JsonResponse({'answer': a / b}, status=200)

class InputFormView(TemplateView):
    template_name = 'articles/lesson_69.html'

    # def post(self, request, *args, **kwargs):
    #     print(json.loads(request.body))
    #     return JsonResponse({"success": "OK"})

