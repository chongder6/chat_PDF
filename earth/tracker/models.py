from django.db import models

class Student(models.Model):
    first_name = models.CharField(max_length=50)
    last_name = models.CharField(max_length=50)
    roll_no = models.CharField(max_length=20, unique=True)


    def __str__(self):
        return f"{self.first_name} {self.last_name} ({self.roll_no})"


class Subject(models.Model):
    name = models.CharField(max_length=100)


    def __str__(self):
        return self.name


class Grade(models.Model):
    student = models.ForeignKey(Student, on_delete=models.CASCADE, related_name='grades')
    subject = models.ForeignKey(Subject, on_delete=models.CASCADE)
    score = models.PositiveIntegerField()
    date = models.DateField()


    class Meta:
        unique_together = ('student', 'subject', 'date')


    def __str__(self):
        return f"{self.student} - {self.subject}: {self.score}"
