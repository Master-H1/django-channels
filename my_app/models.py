from django.db import models
from django.contrib.auth.models import AbstractUser
from django.conf import settings
# Create your models here.

class CustomUser(AbstractUser):
    role_choices = (
        ('doctor', 'doctor'),
        ('lab', 'lab')
    )
    role = models.CharField(max_length=40, choices=role_choices)


class HeartFailureTest(models.Model):
    ChestPainType_CHOICES = [
        ('TA','Typical Angina'),
        ('ATA','Atypical Angina'),
        ('NAP','Non-Anginal Pain'),
        ('ASY','Asymptomatic')
    ]
    
    FastingBS_CHOICES = [
        ('0','No'),
        ('1','Yes')
    ]
    
    RestingECG_CHOICES = [
        ('Normal','Normal'),
        ('ST','ST Abnormality'),
        ('LVH','Left Ventricular Hypertrophy')
    ]
    
    ExerciseAngina_CHOICES = [
        ('N','No'),
        ('Y','Yes')
    ]
    
    ST_Slope_CHOICES = [
        ('Up','Upsloping'),
        ('Flat','Flat'),
        ('Down','Downsloping')
    ]
    
    STATUS_CHOICES = [
        ('pending','Pending'),
        ('lab_test_available','Lab test available'),
        ('completed', 'Completed'),
        ('assigned_medication', 'assigned_medication')
    ]
    doctor_in_charge = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.SET_NULL,null=True,blank=True,
    )
    chestPainType = models.CharField(max_length=100, choices=ChestPainType_CHOICES)
    restingBP = models.IntegerField()
    cholesterol = models.IntegerField(blank=True, null=True)
    fastingBS = models.CharField(max_length=5, choices=FastingBS_CHOICES, blank=True, null=True)
    restingECG = models.CharField(max_length=30, choices=RestingECG_CHOICES)
    maxHR = models.IntegerField()
    exerciseAngina = models.CharField(max_length=20, choices=ExerciseAngina_CHOICES)
    oldpeak = models.FloatField()
    st_Slope = models.CharField(max_length=20, choices=ST_Slope_CHOICES)
    heart_disease = models.IntegerField(null=True, blank=True)  # Result
    created_at = models.DateTimeField(auto_now_add=True, blank=True, null=True)
    status = models.CharField(max_length=20, default="pending", choices=STATUS_CHOICES)
    
    
    # Che# Check whether the fields to be handles by doctor 
    @property
    def is_complete(self):
        return all([
            self.chestPainType, self.restingBP, self.cholesterol, self.fastingBS ,self.restingECG, 
            self.maxHR, self.exerciseAngina, self.oldpeak, self.st_Slope 
        ])
        
    def __str__(self):
        return f"Test# {self.id}"


# Notification
class Notification(models.Model):
    recipient = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='notifications')
    message = models.TextField()
    is_read = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Notification for {self.recipient.username} - Read: {self.is_read}"