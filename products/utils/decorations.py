from products import models



class Decorators(models.Model):
    name = models.CharField(max_length=100)
    time = models.DateTimeField(auto_now_add=True)