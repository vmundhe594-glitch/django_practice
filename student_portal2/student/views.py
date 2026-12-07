from django.shortcuts import render
from datetime import date

def student_profile(request):
    student={
        'name':'vaishnavi Mundhe',
        'course':'full stack python',
        'marks':90.23,
        'total_marks':100,
        'admissin_date' : date(2025,6,15),
        'email':'vaishnavi@1234',
    }
    percentage=(student['marks']/student['total_marks'])*100

    context={
        'student':student,
        'percentage':percentage,
    }

    return render(request,'student_profile.html',context)
# Create your views here.
