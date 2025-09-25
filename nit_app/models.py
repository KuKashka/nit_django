from django.db import models

class Subject(models.Model):
    title = models.CharField(max_length=100)
    description = models.TextField(null=True, blank=True)

    def __str__(self):
        return self.title
    
class Teacher(models.Model):
    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    subject = models.ForeignKey(Subject, on_delete=models.CASCADE, related_name="teachers")

    def __str__(self):
        return f"{self.first_name} {self.last_name}"
    
class ClassMates(models.Model):
    name = models.CharField(max_length=100)
    year = models.IntegerField(default=1)
    def __str__(self):
        return self.name
    

class Student(models.Model):
    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    class_mates = models.ForeignKey(ClassMates, on_delete=models.CASCADE, related_name="students")
    def __str__(self):
        return f"{self.first_name} {self.last_name}"
    
class Schedule(models.Model):
    week_day = models.CharField(max_length=30)
    time_start = models.TimeField()
    subject = models.ForeignKey(Subject, on_delete=models.CASCADE)
    teacher = models.ForeignKey(Teacher, on_delete=models.CASCADE)
    class_mates = models.ForeignKey(ClassMates, on_delete=models.CASCADE)
