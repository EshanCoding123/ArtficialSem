from django.db import models
from django.contrib.auth.models import User
# Create your models here.

#ORM models 
class Course(models.Model):
    owner=models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name="courses",
    ) #foreignKey -> model being refere
    name=models.CharField(max_length=200)
    code=models.CharField(max_length=50,blank=True)
    description=models.TextField(blank=True)
    created_at=models.DateTimeField(auto_now_add=True)

class TutorAgent(models.Model):
    course=models.OneToOneField(
        Course,
        on_delete=models.CASCADE,
        related_name="tutor_agent",
    )
    name=models.CharField(max_length=200)
    system_prompt=models.TextField()
    model_name=models.CharField(
        max_length=100,
        default="gpt-4o-mini"
    )
    temperature=models.FloatField(default=0.2)
    is_active=models.BooleanField(default=True)

class SourceDocument(models.Model):
    DOCUMENT_TYPES=[
        ("textbook", "Textbook"),
        ("recitation", "Recitation"),
        ("exam", "Past Exam"),
        ("notes", "Course Notes"),
        ("other", "Other"),
    ]#type of document for the specific source document
    course=models.ForeignKey(
        Course,
        on_delete=models.CASCADE,
        related_name="documents"
    )
    title=models.CharField(max_length=255)
    document_type=models.CharField(
        max_length=30,
        choices=DOCUMENT_TYPES
    )
    file=models.FileField(upload_to="course_materials/")
    processed=models.BooleanField(default=False)
    created_at=models.DateTimeField(auto_now_add=True)

class DocumentChunk(models.Model):
    document=models.ForeignKey(
        SourceDocument,
        on_delete=models.CASCADE,
        related_name="chunks"
    )
    content=models.TextField()
    page_number=models.PositiveIntegerField(null=True,blank=True)
    section_title=models.CharField(max_length=255,blank=True)
    chunk_index=models.PositiveIntegerField()
    embedding_id=models.CharField(max_length=255,blank=True)
    #need chunk index and embedding ID for RAG

    class Meta:
        ordering=["document","chunk_index"]

class Conversation(models.Model):
    student=models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name="conversations",
    )
    course=models.ForeignKey(
        Course,
        on_delete=models.CASCADE,
        related_name="conversations",
    )
    title=models.CharField(max_length=255,blank=True)
    created_at=models.DateTimeField(auto_now_add=True)
    updated_at=models.DateTimeField(auto_now=True)

class Message(models.Model):
    ROLE_CHOICES=[
        ("user","User"),
        ("assistant","Assistant")
    ]
    conversation=models.ForeignKey(
        Conversation,
        on_delete=models.CASCADE,
        related_name="messages"
    )
    role=models.CharField(max_length=20,choices=ROLE_CHOICES)
    content=models.TextField()
    created_at=models.DateTimeField(auto_now_add=True)

class Citation(models.Model):
    message = models.ForeignKey(
        Message,
        on_delete=models.CASCADE,
        related_name="citations",
    )
    chunk = models.ForeignKey(
        DocumentChunk,
        on_delete=models.CASCADE,
        related_name="citations",
    )
    relevance_score = models.FloatField(null=True, blank=True)