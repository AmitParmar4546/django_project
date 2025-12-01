from django.shortcuts import render, redirect, get_object_or_404
from django.http import JsonResponse
from .models import Quiz, Question, Answer, UserSubmission, UserAnswer
from django.contrib.auth.decorators import login_required
from django.utils import timezone
from events.models import Event

def home(request):
    quizzes = Quiz.objects.filter(is_active=True)[:5]
    submissions = UserSubmission.objects.all()[:5]
    context = {
        'quizzes': quizzes,
        'submissions': submissions,
        'total_quizzes': Quiz.objects.count(),
        'total_submissions': UserSubmission.objects.count(),
    }
    return render(request, 'quiz/home.html', context)

def quiz_list(request):
    quizzes = Quiz.objects.filter(is_active=True)
    difficulty = request.GET.get('difficulty')
    search = request.GET.get('search')
    
    if difficulty:
        quizzes = quizzes.filter(difficulty=difficulty)
    if search:
        quizzes = quizzes.filter(title__icontains=search)
    
    context = {
        'quizzes': quizzes,
        'difficulties': Quiz.DIFFICULTY_CHOICES,
    }
    return render(request, 'quiz/quiz_list.html', context)

def quiz_detail(request, quiz_id):
    quiz = get_object_or_404(Quiz, id=quiz_id, is_active=True)
    context = {'quiz': quiz}
    return render(request, 'quiz/quiz_detail.html', context)

def quiz_attempt(request, quiz_id):
    quiz = get_object_or_404(Quiz, id=quiz_id, is_active=True)
    questions = quiz.questions.all().order_by('order')
    context = {
        'quiz': quiz,
        'questions': questions,
        'total_questions': questions.count(),
    }
    return render(request, 'quiz/quiz_attempt.html', context)

def quiz_submit(request, quiz_id):
    if request.method != 'POST':
        return redirect('quiz:quiz_list')
    
    quiz = get_object_or_404(Quiz, id=quiz_id)
    user_name = request.POST.get('user_name', 'Anonymous')
    time_taken = int(request.POST.get('time_taken', 0))
    
    questions = quiz.questions.all()
    correct_count = 0
    
    submission = UserSubmission.objects.create(
        quiz=quiz,
        user=request.user if request.user.is_authenticated else None,
        user_name=user_name,
        total_questions=questions.count(),
        submitted_at=timezone.now(),
    )
    
    for question in questions:
        answer_id = request.POST.get(f'question_{question.id}')
        
        if answer_id:
            try:
                answer = Answer.objects.get(id=answer_id)
                is_correct = answer.is_correct
                if is_correct:
                    correct_count += 1
                
                UserAnswer.objects.create(
                    submission=submission,
                    question=question,
                    answer=answer,
                    is_correct=is_correct,
                )
            except Answer.DoesNotExist:
                pass
    
    submission.correct_answers = correct_count
    submission.score_percentage = (correct_count / questions.count() * 100) if questions.count() > 0 else 0
    submission.save()
    
    return redirect('quiz:quiz_result', submission_id=submission.id)

def quiz_result(request, submission_id):
    submission = get_object_or_404(UserSubmission, id=submission_id)
    answers = submission.answers.all()
    context = {
        'submission': submission,
        'answers': answers,
        'passed': submission.is_passed,
    }
    return render(request, 'quiz/quiz_result.html', context)

def quiz_history(request):
    if request.user.is_authenticated:
        submissions = UserSubmission.objects.filter(user=request.user).order_by('-submitted_at')
    else:
        submissions = UserSubmission.objects.none()
    
    context = {
        'submissions': submissions,
        'total_attempts': submissions.count(),
        'total_passed': submissions.filter(is_passed=True).count(),
        'avg_score': sum([s.score_percentage for s in submissions]) / max(submissions.count(), 1),
    }
    return render(request, 'quiz/quiz_history.html', context)

def admin_dashboard(request):
    if not request.user.is_staff:
        return redirect('quiz:home')
    
    from django.db.models import Count, Avg
    
    context = {
        'total_quizzes': Quiz.objects.count(),
        'total_questions': Question.objects.count(),
        'total_submissions': UserSubmission.objects.count(),
        'total_events': Event.objects.count(),
        'avg_score': UserSubmission.objects.aggregate(Avg('score_percentage'))['score_percentage__avg'] or 0,
        'pass_rate': (UserSubmission.objects.filter(is_passed=True).count() / max(UserSubmission.objects.count(), 1) * 100),
        'recent_submissions': UserSubmission.objects.all().order_by('-submitted_at')[:10],
        'quizzes_by_difficulty': Quiz.objects.values('difficulty').annotate(count=Count('id')),
    }
    return render(request, 'quiz/admin_dashboard.html', context)

