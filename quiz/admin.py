from django.contrib import admin
from .models import Quiz, Question, Answer, UserSubmission, UserAnswer

class AnswerInline(admin.TabularInline):
    model = Answer
    extra = 1

@admin.register(Quiz)
class QuizAdmin(admin.ModelAdmin):
    list_display = ('title', 'difficulty', 'is_active', 'created_at')
    list_filter = ('is_active', 'difficulty')
    search_fields = ('title', 'description')

@admin.register(Question)
class QuestionAdmin(admin.ModelAdmin):
    list_display = ('text', 'quiz', 'question_type', 'order')
    inlines = [AnswerInline]

@admin.register(Answer)
class AnswerAdmin(admin.ModelAdmin):
    list_display = ('text', 'question', 'is_correct', 'order')

@admin.register(UserSubmission)
class UserSubmissionAdmin(admin.ModelAdmin):
    list_display = ('user_name', 'quiz', 'score_percentage', 'is_passed', 'submitted_at')
    readonly_fields = ('score', 'score_percentage', 'submitted_at')
    
    def has_add_permission(self, request):
        return False

@admin.register(UserAnswer)
class UserAnswerAdmin(admin.ModelAdmin):
    list_display = ('submission', 'question', 'is_correct')
    
    def has_add_permission(self, request):
        return False
