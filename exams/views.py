from django.shortcuts import render, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.db.models import F
from .models import Exam, Question, Choice
from users.models import UserProfile
import random

@login_required
def exam_list(request):
    """
    Displays a list of exams available to the logged-in user based on their subscription level.
    """
    user_profile = UserProfile.objects.get(user=request.user)
    subscription_level = user_profile.subscription_level

    # Determine which exams to show based on the user's subscription level
    if subscription_level == 'premium':
        exams = Exam.objects.all()
    elif subscription_level == 'paid':
        exams = Exam.objects.filter(subscription_level__in=['free', 'paid'])
    else: # free user
        exams = Exam.objects.filter(subscription_level='free')

    context = {
        'exams': exams
    }
    return render(request, 'exams/exam_list.html', context)

@login_required
def take_exam(request, exam_id):
    """
    Handles both displaying the exam (GET) and grading it (POST).
    """
    exam = get_object_or_404(Exam, pk=exam_id)
    user_profile = UserProfile.objects.get(user=request.user)

    # Check if the user has permission to view this exam
    subscription_level = user_profile.subscription_level
    allowed_levels = []
    if subscription_level == 'premium':
        allowed_levels = ['free', 'paid', 'premium']
    elif subscription_level == 'paid':
        allowed_levels = ['free', 'paid']
    else:
        allowed_levels = ['free']

    if exam.subscription_level not in allowed_levels:
        context = {'message': "Access Denied. You do not have the required subscription to view this exam."}
        return render(request, 'exams/access_denied.html', context)

    if request.method == 'POST':
        score = 0
        total_questions = 0
        # Iterate through the submitted answers
        for question in exam.questions.all():
            total_questions += 1
            # The name of the input is "question_X" where X is the question ID
            submitted_choice_id = request.POST.get(f'question_{question.id}')
            
            # Check if an answer was submitted for this question
            if submitted_choice_id:
                # Find the submitted choice and check if it is correct
                submitted_choice = get_object_or_404(Choice, pk=submitted_choice_id)
                if submitted_choice.is_correct:
                    score += 1
        
        # Save the attempt to the database
        ExamAttempt.objects.create(
            student=request.user,
            exam=exam,
            score=score,
            total_questions=total_questions
        )

        context = {
            'score': score,
            'total_questions': total_questions,
            'exam': exam,
        }
        return render(request, 'exams/exam_results.html', context)

    else: # GET request
        # Get all questions for the exam and randomize their order
        questions = list(exam.questions.all())
        random.shuffle(questions)

        # For each question, randomize the order of its choices
        for question in questions:
            question.shuffled_choices = list(question.choices.all())
            random.shuffle(question.shuffled_choices)

        context = {
            'exam': exam,
            'questions': questions
        }
        return render(request, 'exams/take_exam.html', context)
