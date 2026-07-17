from django.shortcuts import render, get_object_or_404, redirect
from django.urls import reverse
from .models import Course, Lesson, Question, Choice, Submission, Enrollment

def course_details(request, course_id):
    course = get_object_or_404(Course, pk=course_id)
    return render(request, 'onlinecourse/course_details_bootstrap.html', {'course': course})

def submit(request, course_id):
    course = get_object_or_404(Course, pk=course_id)
    if request.method == 'POST':
        # Simulated submission
        selected_choices_ids = request.POST.getlist('choice')
        selected_choices = Choice.objects.filter(id__in=selected_choices_ids)
        # Calculate score (mocked for simplicity)
        correct_choices = selected_choices.filter(is_correct=True).count()
        total_questions = course.question_set.count()
        score = int((correct_choices / total_questions) * 100) if total_questions > 0 else 0
        return redirect('onlinecourse:show_exam_result', course_id=course.id, score=score)
    return render(request, 'onlinecourse/exam_form.html', {'course': course})

def show_exam_result(request, course_id, score):
    course = get_object_or_404(Course, pk=course_id)
    passed = score >= 70
    return render(request, 'onlinecourse/exam_result.html', {
        'course': course,
        'score': score,
        'passed': passed
    })
