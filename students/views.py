from django.shortcuts import render, redirect
from .models import Student

def student_list(request):
    query = request.GET.get('q', '')
    if query:
        students = Student.objects.filter(name__icontains=query)
    else:
        students = Student.objects.all()
    return render(request, 'students/list.html', {'students': students, 'query': query})

def add_student(request):
    if request.method == 'POST':
        try:
            name = request.POST['name']
            age = request.POST['age']
            course = request.POST['course']
            Student.objects.create(name=name, age=int(age), course=course)
        except Exception as e:
            print("Error:", e)
        return redirect('student_list')
    return render(request, 'students/add.html')

def edit_student(request, id):
    try:
        student = Student.objects.get(id=id)
    except Student.DoesNotExist:
        return redirect('student_list')
    if request.method == 'POST':
        try:
            student.name = request.POST['name']
            student.age = int(request.POST['age'])
            student.course = request.POST['course']
            student.save()
        except Exception as e:
            print("Error:", e)
        return redirect('student_list')
    return render(request, 'students/edit.html', {'student': student})

def delete_student(request, id):
    Student.objects.get(id=id).delete()
    return redirect('student_list')