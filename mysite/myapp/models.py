from django.db import models

# Create your models here.
class Product(models.Model):

  def __str__(self):
    return self.name

  name = models.CharField(max_length=100)
  price = models.FloatField()
  description = models.TextField()
  image = models.ImageField(upload_to='images/') # to use imagefield need to install pillow package
  slug = models.SlugField(max_length=100)
  stock = models.IntegerField()
  active = models.BooleanField()
