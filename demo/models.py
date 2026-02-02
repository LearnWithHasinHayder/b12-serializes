from django.db import models

# Create your models here.
class Advertisement(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    item = models.CharField(max_length=200)
    description = models.TextField()
    expected_price = models.DecimalField(max_digits=10, decimal_places=2)
    photo = models.ImageField(upload_to='ads/', null=True, blank=True)
    is_approved = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.item} - {self.name}"
    
    class Meta:
        ordering=["-id"]