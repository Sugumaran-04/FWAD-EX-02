
from django.shortcuts import render, redirect, get_object_or_404
from .models import CourseRegistration

# Home page
def home(request):
    return render(request, 'course/home.html')


# Add course registration
def add_course(request):
    if request.method == 'POST':
        CourseRegistration.objects.create(
            student_name=request.POST['student_name'],
            register_number=request.POST['register_number'],
            course_name=request.POST['course_name'],
            department=request.POST['department'],
            semester=request.POST['semester'],
            email=request.POST['email']
        )
        return redirect('course_list')

    return render(request, 'course/add_course.html')


# Display all registrations
def course_list(request):
    courses = CourseRegistration.objects.all()
    return render(request, 'course/course_list.html', {
        'courses': courses
    })


# Edit registration
def edit_course(request, id):
    course = get_object_or_404(CourseRegistration, id=id)

    if request.method == 'POST':
        course.student_name = request.POST['student_name']
        course.register_number = request.POST['register_number']
        course.course_name = request.POST['course_name']
        course.department = request.POST['department']
        course.semester = request.POST['semester']
        course.email = request.POST['email']

        course.save()
        return redirect('course_list')

    return render(request, 'course/edit_course.html', {
        'course': course
    })


# Delete registration
def delete_course(request, id):
    course = get_object_or_404(CourseRegistration, id=id)

    if request.method == 'POST':
        course.delete()

    return redirect('course_list')
