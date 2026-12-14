from django.shortcuts import render
from django.http import HttpResponse, request  , HttpResponseRedirect
from django.template import loader
from django.urls import reverse
from .models import CRUDOPS
# Create your views here.

def index(request):
    template = loader.get_template('CRUD OPS.html')
    name= CRUDOPS.objects.all().values()
    context={
        'objects':name}
    return HttpResponse(template.render(context,request))
def addrecord(request):
        x=request.POST.get('firstname')
        y=request.POST.get('lastname')
        obj=CRUDOPS(firstname=x,lastname=y)
        obj.save()
        return HttpResponseRedirect(reverse('index'))
def delete(request, id):
    obj=CRUDOPS.objects.get(id=id)
    obj.delete()
    return HttpResponseRedirect(reverse('index'))
def edit(request, id):
    obj=CRUDOPS.objects.get(id=id)
    template = loader.get_template('edit.html')
    context={
        'x':obj}
    return HttpResponse(template.render(context,request))
def editrecord(request, id):
    obj=CRUDOPS.objects.get(id=id)
    obj.firstname=request.POST.get('editfirstname')
    obj.lastname=request.POST.get('editlastname')
    obj.save()
    return HttpResponseRedirect(reverse('index'))