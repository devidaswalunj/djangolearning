from django.urls import path
from testapp import views
urlpatterns = [
    path('firstview/', views.firstview),
    path('secondview/', views.secondview),
]
 