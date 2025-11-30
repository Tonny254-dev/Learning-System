from django.shortcuts import render, redirect, get_object_or_404
from .models import Course, Trainer, Announcement

def dashboard(request):
    total_courses = Course.objects.count()
    total_trainers = Trainer.objects.count()
    total_announcements = Announcement.objects.count()

    context = {
        'total_courses': total_courses,
        'total_trainers': total_trainers,
        'total_announcements': total_announcements,
    }

    return render(request, 'dashboard.html', context)

def courses_list(request):
    courses = Course.objects.all()
    return render(request, 'courses_list.html', {'courses': courses})

def course_detail(request, id):
    course = get_object_or_404(Course, id=id)
    return render(request, 'course_detail.html', {'course': course})

def course_create(request):
    if request.method == 'POST':
        title = request.POST.get('title')
        description = request.POST.get('description')
        duration = request.POST.get('duration')
        Course.objects.create(title=title, description=description, duration=duration)
        return redirect('courses_list')
    return render(request, 'course_form.html')

def course_edit(request, id):
    course = get_object_or_404(Course, id=id)
    if request.method == 'POST':
        course.title = request.POST.get('title')
        course.description = request.POST.get('description')
        course.duration = request.POST.get('duration')
        course.save()
        return redirect('courses_list')
    return render(request, 'course_form.html', {'course': course})

def course_delete(request, id):
    course = get_object_or_404(Course, id=id)
    course.delete()
    return redirect('courses_list')

def trainer_list(request):
    trainers = Trainer.objects.all()
    return render(request, 'trainer_list.html', {'trainers': trainers})

def trainer_detail(request, id):
    trainer = get_object_or_404(Trainer, id=id)
    return render(request, 'trainer_detail.html', {'trainer': trainer})

def trainer_create(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        bio = request.POST.get('bio')
        experience_years = request.POST.get('experience_years')
        Trainer.objects.create(name=name, bio=bio, experience_years=experience_years)
        return redirect('trainer_list')
    return render(request, 'trainer_form.html')

def trainer_edit(request, id):
    trainer = get_object_or_404(Trainer, id=id)
    if request.method == 'POST':
        trainer.name = request.POST.get('name')
        trainer.bio = request.POST.get('bio')
        trainer.experience_years = request.POST.get('experience_years')
        trainer.save()
        return redirect('trainer_list')
    return render(request, 'trainer_form.html', {'trainer': trainer})

def trainer_delete(request, id):
    trainer = get_object_or_404(Trainer, id=id)
    trainer.delete()
    return redirect('trainer_list')

def announcement_list(request):
    announcements = Announcement.objects.all()
    return render(request, 'announcement_list.html', {'announcements': announcements})

def announcement_detail(request, id):
    announcement = get_object_or_404(Announcement, id=id)
    return render(request, 'announcement_detail.html', {'announcement': announcement})

def announcement_create(request):
    if request.method == 'POST':
        title = request.POST.get('title')
        message = request.POST.get('message')
        Announcement.objects.create(title=title, message=message)
        return redirect('announcement_list')
    return render(request, 'announcement_form.html')

def announcement_edit(request, id):
    announcement = get_object_or_404(Announcement, id=id)
    if request.method == 'POST':
        announcement.title = request.POST.get('title')
        announcement.message = request.POST.get('message')
        announcement.save()
        return redirect('announcement_list')
    return render(request, 'announcement_form.html', {'announcement': announcement})

def announcement_delete(request, id):
    announcement = get_object_or_404(Announcement, id=id)
    announcement.delete()
    return redirect('announcement_list')
