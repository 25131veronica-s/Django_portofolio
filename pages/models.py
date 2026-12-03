from django.db import models


class Education(models.Model):
    school = models.CharField(max_length=200)
    course = models.CharField(max_length=200)
    year = models.CharField(max_length=50)
    

    def _str_(self):
        return self.school


class Skill(models.Model):
    name = models.CharField(max_length=100)

    def _str_(self):
        return self.name


class Project(models.Model):
    name = models.CharField(max_length=200)
    description = models.TextField()
    link = models.URLField(blank=True)

    def _str_(self):
        return self.name


class ContactMessage(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    message = models.TextField()
    date_sent = models.DateTimeField(auto_now_add=True)
   
    def _str_(self):
        return self.name
    
