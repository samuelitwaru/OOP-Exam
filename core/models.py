from django.db import models

# Create your models here.
class Job(models.Model):
    title = models.CharField(max_length=100)
    post_date = models.DateField(auto_now_add=True)
    company = models.CharField(max_length=100)
    skills = models.ManyToManyField('Skill', related_name='jobs')

    def __str__(self):
        return self.title
    

class Skill(models.Model):
    slug = models.SlugField(unique=True)
    name = models.CharField(max_length=50, unique=True)
    # jobs = models.ManyToManyField(Job, related_name='skills')

    def __str__(self):
        return self.name