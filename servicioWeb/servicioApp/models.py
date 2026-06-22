from django.db import models

# Create your models here.
class Student(models.Model):
    id = models.IntegerField(primary_key=True)
    name = models.CharField(max_length=20)
    score = models.DecimalField(max_digits=4,decimal_places=2)
    subject = models.CharField(max_length=20)

    def __str__(self):
        return F'Estudiante {self.id}: {self.name} {self.subject}'