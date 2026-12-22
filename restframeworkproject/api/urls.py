from django.urls import path
from restframeworkapp.views import EmployeeView, DetailsEmployee

urlpatterns = [
    path("list/", EmployeeView.as_view()),
    path("detailsemp/<id>",DetailsEmployee.as_view()),
]
