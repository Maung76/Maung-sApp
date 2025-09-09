from django.db import models

class Member(models.Model):
    name=models.CharField(max_length=100)
    email=models.EmailField(max_length=100)
    age = models.IntegerField(default=0)
    birthday =models.DateField()

    def __str__(self):
        return '<Member:id' + str(self.id) + ', ' + self.name + '(' + str(self.age) + '), Birthday: ' + str(self.birthday) + '>'
    

    

# Create your models here.
