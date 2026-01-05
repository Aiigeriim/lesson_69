from django.urls import path

from api_v1.views import get_token_view, add, subtract, multiply, divide, InputFormView

app_name = 'api_v1'

urlpatterns = [
    path('get-csrf/', get_token_view, name='get-csrf'),
    path('add/', add, name='add'),
    path('subtract/', subtract, name='subtract'),
    path('multiply/', multiply, name='multiply'),
    path('divide/', divide, name='divide'),
    path('', InputFormView.as_view(), name='action'),

]
