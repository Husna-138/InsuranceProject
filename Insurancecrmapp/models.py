from django.db import models
from django.contrib.auth.models import AbstractUser

# Create your models here.
class CustomUser(AbstractUser):
    user_type = models.CharField(max_length=255, default='1')
    status = models.IntegerField(default=0)

    def __str__(self):
        return self.username
    

class Agent(models.Model):
    user=models.ForeignKey(CustomUser,on_delete=models.CASCADE,null=True)
    Image=models.ImageField(blank=True,upload_to="image/",null=True)
    Age=models.IntegerField(null=True)
    Address=models.CharField(null=True,max_length=255)
    Mobile_number=models.CharField(max_length=255)


class Campaign(models.Model):
    user = models.ForeignKey(CustomUser, on_delete=models.CASCADE, null=True)
    image = models.ImageField(upload_to='image/', blank=True, null=True)
    location = models.CharField(max_length=255, blank=True, null=True)
    date = models.DateField(null=True)
    time = models.TimeField(null=True)
    name = models.CharField(max_length=255, blank=True, null=True)
    description = models.CharField(max_length=255, blank=True, null=True)
    is_added = models.BooleanField(default=False)
    agents = models.ManyToManyField(Agent, blank=True)  # ✅ Changed from ForeignKey to ManyToMany

    def __str__(self):
        return f"Campaign by {self.user.username} at {self.location}"


class Client(models.Model):
    COMPANY_CHOICES = [
        ('company_a', 'Company A'),
        ('company_b', 'Company B'),
        ('company_c', 'Company C'),
    ]

    INSURANCE_CHOICES = [
        ('life', 'Life Insurance'),
        ('health', 'Health Insurance'),
        ('auto', 'Auto Insurance'),
    ]

    CLAIM_STATUS_CHOICES = [
        ('approved', 'Approved'),
        ('pending', 'Pending'),
        ('rejected', 'Rejected'),
    ]
    
    name = models.CharField(max_length=100)
    number = models.CharField(max_length=15)
    address = models.TextField()
    age = models.IntegerField(null=True,blank=True)
    date_of_birth = models.DateField()
    profession = models.CharField(max_length=100)
    qualification = models.CharField(max_length=100)
    annual_income = models.DecimalField(max_digits=10, decimal_places=2)
    aadhar_card_number = models.CharField(max_length=12)
    pan_card_number = models.CharField(max_length=10)
    income_level = models.CharField(max_length=50)
    presence_of_kids = models.BooleanField()
    source_of_information = models.CharField(max_length=100)
    customer_service_satisfaction = models.IntegerField()
    claim_satisfaction = models.IntegerField()
    insurance_markup_area = models.CharField(max_length=100)
    agent_visited_policy = models.BooleanField()
    willingness_to_purchase_insurance = models.BooleanField()
    willingness_to_share_previous_insurance = models.BooleanField()
    customer_preferences = models.TextField()
    agent_notes = models.TextField()
    willingness_to_switch_insurance = models.BooleanField()
    existing_profile_details = models.TextField()
    company_name = models.CharField(max_length=50, choices=COMPANY_CHOICES)
    insurance = models.CharField(max_length=50, choices=INSURANCE_CHOICES)
    claim_status = models.CharField(max_length=50, choices=CLAIM_STATUS_CHOICES)
    user = models.ForeignKey(CustomUser, on_delete=models.CASCADE, null=True)
    agent=models.ForeignKey(Agent, on_delete=models.CASCADE, null=True)
    campaign=models.ForeignKey(Campaign, on_delete=models.CASCADE, null=True)
    is_added = models.BooleanField(default=False)
    
    
    def __str__(self):
        return self.name
