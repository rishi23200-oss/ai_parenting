# core/models.py
from django.db import models
from django.contrib.auth.models import User

# ---------- Parent profile (one-to-one with Django User) ----------
class ParentProfile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    phone = models.CharField(max_length=30, blank=True)
    city = models.CharField(max_length=100, blank=True)

    def __str__(self):
        return self.user.get_full_name() or self.user.username

# ---------- Child ----------
class Child(models.Model):
    GENDER_CHOICES = [('M','Male'),('F','Female'),('O','Other/Prefer not to say')]
    parent = models.ForeignKey(ParentProfile, on_delete=models.CASCADE, related_name='children')
    name = models.CharField(max_length=150)
    age = models.PositiveIntegerField()           # in years
    school_class = models.CharField(max_length=30, blank=True)   # "5", "LKG" etc.
    gender = models.CharField(max_length=1, choices=GENDER_CHOICES, default='O')
    interests = models.CharField(max_length=250, blank=True, help_text="comma separated interests, e.g. chess,coding,art")

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    def __str__(self): return f"{self.name} ({self.age} yrs)"

# ---------- AgeGuide: age-range based canonical guide ----------
class AgeGuide(models.Model):
    min_age = models.PositiveIntegerField()
    max_age = models.PositiveIntegerField()
    title = models.CharField(max_length=200, blank=True)
    mental = models.TextField(blank=True)
    physical = models.TextField(blank=True)
    academic = models.TextField(blank=True)
    psychological = models.TextField(blank=True)
    notes = models.TextField(blank=True)

    class Meta:
        unique_together = ('min_age','max_age')
    def __str__(self):
        return f"{self.min_age}-{self.max_age} yrs: {self.title or 'Guide'}"

# ---------- Content categories (for books/blogs/videos) ----------
class ContentCategory(models.Model):
    name = models.CharField(max_length=120)
    slug = models.SlugField(max_length=120, unique=True)

    def __str__(self): return self.name

# ---------- Generic content (base class) ----------
class ContentItem(models.Model):
    TYPE_CHOICES = [('book','Book'), ('blog','Blog'), ('video','Video'), ('case_study','Case Study'), ('research','Research')]
    title = models.CharField(max_length=300)
    content_type = models.CharField(max_length=30, choices=TYPE_CHOICES)
    description = models.TextField(blank=True)
    # age range applicability
    age_min = models.PositiveIntegerField(default=1)
    age_max = models.PositiveIntegerField(default=21)
    # domain/category - helpful for filters: mental, physical, academic, psychological
    category = models.ForeignKey(ContentCategory, null=True, blank=True, on_delete=models.SET_NULL)
    # for books/blogs - optional link / external url
    link = models.URLField(blank=True)
    # for videos - store embed url (https://www.youtube.com/embed/VIDEO_ID...)
    embed_url = models.URLField(blank=True)
    author = models.CharField(max_length=200, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self): return f"{self.title} ({self.content_type})"

# ---------- Opportunity (competitions, scholarships, exams) ----------
class Opportunity(models.Model):
    title = models.CharField(max_length=250)
    desc = models.TextField(blank=True)
    eligibility = models.CharField(max_length=200, blank=True)   # e.g., class 5-8
    link = models.URLField(blank=True)
    age_min = models.PositiveIntegerField(blank=True, null=True)
    age_max = models.PositiveIntegerField(blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self): return self.title

# ---------- Parent Task / Checklist item ----------
class ParentTask(models.Model):
    title = models.CharField(max_length=250)
    description = models.TextField(blank=True)
    suggested_for_min_age = models.PositiveIntegerField(blank=True, null=True)
    suggested_for_max_age = models.PositiveIntegerField(blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    def __str__(self): return self.title

# ---------- TaskProgress: child-specific progress tracking ----------
class TaskProgress(models.Model):
    task = models.ForeignKey(ParentTask, on_delete=models.CASCADE)
    child = models.ForeignKey(Child, on_delete=models.CASCADE)
    done = models.BooleanField(default=False)
    note = models.TextField(blank=True)
    completed_at = models.DateTimeField(blank=True, null=True)

    class Meta:
        unique_together = ('task','child')

    def __str__(self): return f"{self.child.name} - {self.task.title[:30]} - {'Done' if self.done else 'Pending'}"
