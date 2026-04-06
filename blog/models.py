from django.db import models
from django.contrib.auth.models import User

# Create your models here.
class Home(models.Model):
    nomi = models.CharField(max_length = 100)
    narx = models.IntegerField()
    rasm = models.ImageField(upload_to = 'images/')

    def __str__(self):
        return self.nomi



class Home2(models.Model):
    nomi = models.CharField(max_length = 100)
    narx = models.IntegerField()
    rasm = models.ImageField(upload_to = 'images/')

    def __str__(self):
        return self.nomi

class Home1(models.Model):
    nomi = models.CharField(max_length = 100)
    narx = models.IntegerField()
    rasm = models.ImageField(upload_to = 'images/')

    def __str__(self):
        return self.nomi



class Home3(models.Model):
    nomi = models.CharField(max_length = 100)
    narx = models.IntegerField()
    rasm = models.ImageField(upload_to = 'images/')

    def __str__(self):
        return self.nomi

class Home4(models.Model):
    nomi = models.CharField(max_length = 100)
    narx = models.IntegerField()
    rasm = models.ImageField(upload_to = 'images/')

    def __str__(self):
        return self.nomi



class Home5(models.Model):
    nomi = models.CharField(max_length = 100)
    narx = models.IntegerField()
    rasm = models.ImageField(upload_to = 'images/')

    def __str__(self):
        return self.nomi


class Comments(models.Model):
    home = models.ForeignKey(Home5, on_delete=models.CASCADE , related_name='comments')
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    text = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    def __str__(self):
        return self.text