from django.shortcuts import render
from .models import Employee

# Create your views here.


def getEmployee(request,pk):
    all_employees = Employee.objects.all()

    if pk:
        context = {
            "employees":all_employees.filter(id=pk)
        }
        return render(request,'home.html',context)


    context = {
        'employees':all_employees,
    }
    return render(request,'home.html',context)
