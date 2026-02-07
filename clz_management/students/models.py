from django.db import models

class Student(models.Model):
    name = models.CharField(max_length=100)
    roll_no = models.IntegerField(unique=True)
    department = models.CharField(max_length=100)
    semester = models.IntegerField()
    email = models.EmailField()
    subjects=models.ManyToManyField('subject')
    photo = models.ImageField(upload_to='student_photos/', blank=True, null=True)
   
    def __str__(self):
        return f"{self.roll_no}- { self.name}"
    
class Subject(models.Model):
    subject_code = models.CharField(max_length=20, unique=True)
    subject_name = models.CharField(max_length=100)
    department = models.CharField(max_length=100)
    semester = models.IntegerField()

    def __str__(self):
        return self.subject_name

class Attendance(models.Model):
    STATUS_CHOICES = (
        ('Present', 'Present'),
        ('Absent', 'Absent'),
    )

    student = models.ForeignKey(Student, on_delete=models.CASCADE)
    subject = models.ForeignKey(Subject, on_delete=models.CASCADE)
    date = models.DateField()
    status = models.CharField(max_length=10, choices=STATUS_CHOICES)

    class Meta:
        unique_together = ('student', 'subject', 'date')

    def __str__(self):
        return f"{self.student.name} - {self.subject.subject_name} - {self.date}"

class Marks(models.Model):
    EXAM_TYPE_CHOICES = (
        ('Internal', 'Internal'),
        ('Final', 'Final'),
    )

    student = models.ForeignKey(Student, on_delete=models.CASCADE)
    subject = models.ForeignKey(Subject, on_delete=models.CASCADE)
    exam_type = models.CharField(max_length=20, choices=EXAM_TYPE_CHOICES)
    marks = models.PositiveIntegerField()

    class Meta:
        unique_together = ('student', 'subject', 'exam_type')

    def __str__(self):
        return f"{self.student.name} - {self.subject.subject_name}"
