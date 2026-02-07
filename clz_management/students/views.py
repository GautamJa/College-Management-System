from django.shortcuts import render, redirect, get_object_or_404
from .models import Student,Attendance,Marks
from .forms import StudentForm
from django.contrib.auth.decorators import login_required, permission_required
from django.shortcuts import render
from django.db.models import Count, Avg
import json

# ==========================
# STUDENT LIST (ALL USERS)
# ==========================
@login_required
@permission_required('students.view_student', raise_exception=True)
def student_list(request):
    students = Student.objects.all()
    q = request.GET.get('q')
    if q:
        students = students.filter(name__icontains=q)
    return render(request, 'students/student_list.html', {'students': students})


@login_required
@permission_required('students.add_student', raise_exception=True)
def student_create(request):
    students = Student.objects.all()
    return render(request, 'students/student_list.html', {'students': students})

def student_create(request):
    form = StudentForm(request.POST or None)
    if form.is_valid():
        form.save()
        return redirect('student_list')
    return render(request, 'students/student_form.html', {'form': form})

@login_required
@permission_required('students.add_student', raise_exception=True)
def student_update(request):
    students = Student.objects.all()
    return render(request, 'students/student_list.html', {'students': students})@login_required

def student_update(request, id):
    student = get_object_or_404(Student, id=id)
    form = StudentForm(request.POST or None, instance=student)
    if form.is_valid():
        form.save()
        return redirect('student_list')
    return render(request, 'students/student_form.html', {'form': form})

@login_required
@permission_required('students.add_student', raise_exception=True)
def student_delete(request):
    students = Student.objects.all()
    return render(request, 'students/student_list.html', {'students': students})

def student_delete(request, id):
    student = get_object_or_404(Student, id=id)
    student.delete()
    return redirect('student_list')



def dashboard(request):
    total_students = Student.objects.count()

    # Students per department
    students_per_department_qs = Student.objects.values('department').annotate(count=Count('id'))
    students_per_department = {
        'labels': [d['department'] for d in students_per_department_qs],
        'data': [d['count'] for d in students_per_department_qs]
    }

    # Students per semester
    students_per_semester_qs = Student.objects.values('semester').annotate(count=Count('id'))
    students_per_semester = {
        'labels': [d['semester'] for d in students_per_semester_qs],
        'data': [d['count'] for d in students_per_semester_qs]
    }

    # Average marks per subject
    marks_avg_qs = Marks.objects.values('subject__subject_name').annotate(avg_marks=Avg('marks'))
    marks_avg_per_subject = {
        'labels': [d['subject__subject_name'] for d in marks_avg_qs],
        'data': [d['avg_marks'] for d in marks_avg_qs]
    }

    context = {
        'total_students': total_students,
        'students_per_department': json.dumps(students_per_department),
        'students_per_semester': json.dumps(students_per_semester),
        'marks_avg_per_subject': json.dumps(marks_avg_per_subject),
    }

    return render(request, 'students/dashboard.html', context)
