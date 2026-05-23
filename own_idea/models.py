from django.db import models

# Create your models here.
class School (models.Model):
    name = models.CharField(max_length=10)
    phone_number = models.CharField(max_length=10)
    address = models.TextField()
    # school_name = models.CharField(max_length=10)
    

    def __str__(self):
        return self.name
# class Course(models.Model):
#     name = models.CharField(max_length=10)
#     subject = models.CharField(max_length=10)
#     email_id = models.CharField(max_length=10)
#     phone_number = models.IntegerField()
#     address = models.CharField(max_length=10)
#     # school = models.ForeignKey(School,on_delete=models.CASCADE)
#     # school = models.ForeignKey(School,on_delete=models.CASCADE)
    
#     def __str__(self):
#          return f"{self.name} ({self.subject})"

# own_idea/models.py

class Course(models.Model):
    name = models.CharField(max_length=100)
    school = models.ForeignKey(School, on_delete=models.CASCADE, null=True, blank=True)
  # New or modified field
