from django.db import models
from django.contrib.auth.models import User

# Create your models here.
class PollModel(models.Model):
    question = models.TextField()
    op1 = models.CharField(max_length=50)
    op2 = models.CharField(max_length=50)
    op3 = models.CharField(max_length=50)
    op1c =  models.IntegerField(default=0)
    op2c =  models.IntegerField(default=0)
    op3c =  models.IntegerField(default=0)

    def __str__(self):
        return self.question
    
class VoteRecord(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    poll =  models.ForeignKey(PollModel,on_delete=models.CASCADE)

    class Meta:
        unique_together = ("user","poll")

