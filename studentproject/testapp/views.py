from django.shortcuts import redirect, render
from testapp import models


def studentinfo(request):
    student = models.Student.objects.all()
    return render(request, "testapp/student.html", {"student": student})


def studentinsert(request):
    if request.method == "POST":
        student = models.Student(
            Student_Roll_NO=request.POST.get("roll_no"),
            Student_Name=request.POST.get("name"),
            Student_Mark=request.POST.get("mark"),
        )
        student.save()
        return render(request,"testapp/student_form.html", {"title": "Add student"},
        )

    return render(request, "testapp/student_form.html", {"title": "Add student"})


def studentupdate(request, id):
    student = models.Student.objects.get(id=id)
    if request.method == "POST":
        student.Student_Roll_NO = request.POST.get("roll_no")
        student.Student_Name = request.POST.get("name")
        student.Student_Mark = request.POST.get("mark")
        student.save()
        return redirect("student_info")

    return render(
        request,
        "testapp/student_form.html",
        {"student": student, "title": "Update student"},
    )


def deletestudent(request, id):
    student = models.Student.objects.get(id=id)
    student.delete()
    return redirect("student_info")