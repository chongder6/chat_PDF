from django.shortcuts import render, get_object_or_404, redirect
from django.http import JsonResponse
from .models import Student, Subject, Grade
from .forms import ContactForm
from django.db.models import Avg


def index(request):
    students = Student.objects.all()[:6]
    return render(request, 'templete/tracker/index.html', {'students': students})


def progress(request):
# Show first student or select via GET param
    roll = request.GET.get('roll')
    if roll:
        student = get_object_or_404(Student, roll_no=roll)
    else:
        student = Student.objects.first()


# Build data for chart: average per subject over time or latest score per subject
    grades = Grade.objects.filter(student=student).order_by('date')
# latest score per subject (for simple chart)
    latest = {}
    for g in grades:
        latest[g.subject.name] = g.score


    subjects = list(latest.keys())
    scores = list(latest.values())


    avg_overall = grades.aggregate(avg=Avg('score'))['avg'] if grades.exists() else None


    context = {
        'student': student,
        'subjects': subjects,
        'scores': scores,
        'avg_overall': avg_overall,
    }
    return render(request, 'tracker/progress.html', context)




def about(request):
    return render(request, 'tracker/about.html')




def contact(request):
    if request.method == 'POST':
        form = ContactForm(request.POST)
    if form.is_valid():
# In real app, send email or store message. For now, redirect to thanks (or same page with success)
        return render(request, 'tracker/contact.html', {'form': ContactForm(), 'success': True})
    else:
        form = ContactForm()
    return render(request, 'tracker/contact.html', {'form': form})