from django.shortcuts import render
from django.http import HttpResponse, request  , HttpResponseRedirect
from django.template import loader
from django.urls import reverse
from .models import Students

def index(request):
    students= Students.objects.all()
    
    context = {
        'students': students,   
    }
    return render(request, "index.html", context)
def addstudent(request):
        template = loader.get_template("index.html")
        name = request.POST.get("name")
        department = request.POST.get("department")
        mark = request.POST.get("mark")
        grade = request.POST.get("grade")
        student = Students(name=name, department=department, marks=mark, grade=grade)
        student.save()
        return HttpResponseRedirect(reverse('index'))
def edit(request, id):
    template = loader.get_template("Editrecord.html")
    student = Students.objects.get(id=id)
    context = {
        'student': student,
    }
    return HttpResponse(template.render(context, request))
def editrecord(request, id):
    student = Students.objects.get(id=id)
    student.name = request.POST.get("name")
    student.department = request.POST.get("department")
    student.marks = request.POST.get("marks")
    student.grade = request.POST.get("grade")
    student.save()
    return HttpResponseRedirect(reverse('index'))
def search(request):
    query = request.GET.get('q')
    if query:
        students = Students.objects.filter(name__icontains=query)
    elif not query:
        
        students = Students.objects.all()
        return render (request, "index.html", {'students': students, 'query': query, 'Searchvalidity': True})
    else:
        students = Students.objects.all()
    context = {
        'students': students,
        'query': query,
    }
    return render(request, "index.html", context)
def filter_students(request):
    department = request.GET.get('department')
    if department:
        students = Students.objects.filter(department=department)
    else:
        students = Students.objects.all()
    context = {
        'students': students,
        'department': department,
    }
    return render(request, "index.html", context)

def delete_student(request, id):
    student = Students.objects.get(id=id)
    student.delete()
    return HttpResponseRedirect(reverse('index'))

