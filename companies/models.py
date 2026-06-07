from django.db import models

class Company(models.Model):
    name = models.CharField(max_length=100)
    city = models.CharField(max_length=50)
    address = models.TextField(default="Not Available")
    phone = models.CharField(max_length=20)
    description = models.TextField()

    category = models.CharField(
        max_length=50,
        default="Manufacturer"
    )
    image = models.ImageField(upload_to='companies/', blank=True, null=True)

    def __str__(self):
        return self.name
class Inquiry(models.Model):

    company = models.ForeignKey(
        Company,
        on_delete=models.CASCADE
    )

    name = models.CharField(max_length=100)

    email = models.EmailField()

    message = models.TextField()

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    def __str__(self):
        return self.name
