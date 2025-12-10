from django.db import models

class Painting(models.Model):
    Name = models.CharField(max_length=16)
    Description = models.CharField(max_length=200)
    weight = models.IntegerField()
    status = models.IntegerField(default=0)

    def __str__(self):
        return self.Name
    
