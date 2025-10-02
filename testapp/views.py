from django.shortcuts import render,redirect
from testapp.forms import ToDoForm
from testapp.models import ToDo
# Create your views here.

def read_view(request):
    todo=ToDo.objects.all()
    return render(request,'testapp/index.html',{'todo':todo})

def insert_view(request):
    form=ToDoForm()
    if request.method=='POST':
        form=ToDoForm(request.POST)
        if form.is_valid():
            form.save()
        return redirect('/')
    return render(request,'testapp/insert.html',{'form':form})

def delete_view(request,id):
    t=ToDo.objects.get(id=id)
    t.delete()
    return redirect('/')