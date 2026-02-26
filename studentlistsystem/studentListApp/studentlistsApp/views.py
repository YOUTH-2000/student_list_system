# Import required Django function and classes
from django.shortcuts import render,redirect,get_object_or_404
from. models import Student
from django.http import HttpResponse

# Display all students(READ operation)
def student_list(request):
    # Get all students records from database
    students = Student.objects.all()
    # Send student data to HTML template
    return render(request,'studentlistsApp/student_list.html',{'students': students})

# Create new student (CREATE operation)
def create_student(request):
    # Check if form is submitted
    if request.method == "POST":

        # Create new student using form data
        Student.objects.create(
            name=request.POST['name'],
            email=request.POST['email'],
            gender=request.POST['gender'],
            phone=request.POST['phone'],
        )

        # Redirect to student list page sfter saving
        return redirect('student_list')
    
    # If GET reqquest, show create form
    return render(request, 'studentlistsApp/create.html')

# Update existing student (UPDATE operation )
def update_student(request, id):
    # Get student by id or return 404 error if not found
    student = get_object_or_404(Student, id=id)

    if request.method == "POST":
        # Update student fields
        student.name = request.POST['name']
        student.email = request.POST['email']
        student.gender = request.POST['gender']
        student.phone = request.POST['phone']

        # Save updated data to database
        student.save()
        return redirect('student_list')

    # If GET rwquest, show update form with existing data
    return render(request, 'studentlistsApp/update.html', {'student': student})

# Delete student (DELETE operation)
def delete_student(request, id):
    # Get student by object or return 404 if not found
    student = get_object_or_404(Student, id=id)
    # Delete student from database
    student.delete()
    return redirect('student_list')