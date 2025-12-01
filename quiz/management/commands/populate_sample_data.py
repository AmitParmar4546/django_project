from django.core.management.base import BaseCommand
from quiz.models import Quiz, Question, Answer
from events.models import Event
from django.utils import timezone
from datetime import timedelta

class Command(BaseCommand):
    help = 'Populate sample quizzes, questions, and events'

    def handle(self, *args, **options):
        # Clear existing data
        Quiz.objects.all().delete()
        Event.objects.all().delete()

        # Create Sample Quiz 1
        quiz1 = Quiz.objects.create(
            title="Python Basics",
            description="Test your knowledge of Python fundamentals",
            difficulty="easy",
            passing_score=70,
            duration_minutes=15,
            is_active=True
        )

        # Add questions to quiz1
        q1 = Question.objects.create(
            quiz=quiz1,
            text="What is the correct syntax to print 'Hello World' in Python?",
            question_type="multiple_choice",
            order=1
        )
        Answer.objects.create(question=q1, text="print('Hello World')", is_correct=True, order=1)
        Answer.objects.create(question=q1, text="echo('Hello World')", is_correct=False, order=2)
        Answer.objects.create(question=q1, text="cout << 'Hello World'", is_correct=False, order=3)

        q2 = Question.objects.create(
            quiz=quiz1,
            text="Python is dynamically typed.",
            question_type="true_false",
            order=2
        )
        Answer.objects.create(question=q2, text="True", is_correct=True, order=1)
        Answer.objects.create(question=q2, text="False", is_correct=False, order=2)

        q3 = Question.objects.create(
            quiz=quiz1,
            text="What is the output of: 2 ** 3?",
            question_type="multiple_choice",
            order=3
        )
        Answer.objects.create(question=q3, text="6", is_correct=False, order=1)
        Answer.objects.create(question=q3, text="8", is_correct=True, order=2)
        Answer.objects.create(question=q3, text="9", is_correct=False, order=3)

        # Create Sample Quiz 2
        quiz2 = Quiz.objects.create(
            title="Django ORM",
            description="Master Django's Object-Relational Mapping",
            difficulty="medium",
            passing_score=65,
            duration_minutes=20,
            is_active=True
        )

        q4 = Question.objects.create(
            quiz=quiz2,
            text="What does ORM stand for?",
            question_type="multiple_choice",
            order=1
        )
        Answer.objects.create(question=q4, text="Object-Relational Mapping", is_correct=True, order=1)
        Answer.objects.create(question=q4, text="Object-Related Model", is_correct=False, order=2)
        Answer.objects.create(question=q4, text="Organized Relation Module", is_correct=False, order=3)

        q5 = Question.objects.create(
            quiz=quiz2,
            text="Django models are defined as Python classes.",
            question_type="true_false",
            order=2
        )
        Answer.objects.create(question=q5, text="True", is_correct=True, order=1)
        Answer.objects.create(question=q5, text="False", is_correct=False, order=2)

        # Create Sample Quiz 3
        quiz3 = Quiz.objects.create(
            title="Advanced JavaScript",
            description="Test your advanced JavaScript knowledge",
            difficulty="hard",
            passing_score=75,
            duration_minutes=30,
            is_active=True
        )

        q6 = Question.objects.create(
            quiz=quiz3,
            text="What is a closure in JavaScript?",
            question_type="multiple_choice",
            order=1
        )
        Answer.objects.create(question=q6, text="A function that has access to outer scope variables", is_correct=True, order=1)
        Answer.objects.create(question=q6, text="A loop that closes automatically", is_correct=False, order=2)
        Answer.objects.create(question=q6, text="A built-in JavaScript method", is_correct=False, order=3)

        # Create Sample Events
        now = timezone.now()
        Event.objects.create(
            title="Python Workshop",
            description="Learn Python from basics to advanced",
            date=now + timedelta(days=7),
            location="New York, USA",
            is_active=True
        )

        Event.objects.create(
            title="Django Conference",
            description="Annual Django developers conference",
            date=now + timedelta(days=14),
            location="San Francisco, USA",
            is_active=True
        )

        Event.objects.create(
            title="JavaScript Bootcamp",
            description="Intensive JavaScript training program",
            date=now + timedelta(days=21),
            location="London, UK",
            is_active=True
        )

        self.stdout.write(self.style.SUCCESS('Sample data created successfully!'))
