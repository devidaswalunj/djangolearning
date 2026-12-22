from django.shortcuts import render
from rest_framework.views import APIView
from restframeworkapp.serializer import EmployeeSerializer
from restframeworkapp.models import Employee
from rest_framework.response import Response
from rest_framework import status
# Create your views here.

class EmployeeView(APIView):
    def get(self,request):
        emp=Employee.objects.all()
        serializer=EmployeeSerializer(emp, many=True)
        return Response({'data': serializer.data})

    def post(self, request):
        serializer_data=EmployeeSerializer(data=request.data)
        if serializer_data.is_valid(raise_exception=True):
            obj=serializer_data.save()
            return Response( f"sucess: {obj.name} inserted data")
        return Response(serializer_data.error, status=status.HTTP_400_BAD_Request)

class DetailsEmployee(APIView):
    def get(self,request,id):
        emp=Employee.objects.get(id=id)
        serializer=EmployeeSerializer(emp)
        return Response({'data':serializer.data})

    def put(self,request,id):
        emp=Employee.objects.get(id=id)
        serializer_data=EmployeeSerializer(emp, data=request.data)
        if serializer_data.is_valid(raise_exception=True):
            serializer_data.save()
            return Response(f"sucess: {emp.name}update data")
        return Response(serializer_data.error, status=status.HTTP_400_BAD_Request)


    def delete(self,request,id):
        emp=Employee.objects.get(id=id)
        emp.delete()
        return Response(f"sucess: {emp.name}delete data")