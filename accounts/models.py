from django.db import models
from django.contrib.auth.models import AbstractUser
import uuid


# ----------------------------
# Region Model
# ----------------------------
class Region(models.Model):
    name = models.CharField(max_length=100, unique=True)

    def __str__(self):
        return self.name


# ----------------------------
# Custom User Model
# ----------------------------
class User(AbstractUser):

    ROLE_CHOICES = (
        ('citizen', 'Citizen'),
        ('bou_officer', 'Bank of Uganda Officer'),
        ('admin', 'System Administrator'),
    )

    GENDER_CHOICES = (
        ('male', 'Male'),
        ('female', 'Female'),
    )

    role = models.CharField(
        max_length=20,
        choices=ROLE_CHOICES,
        default='citizen'
    )

    gender = models.CharField(
        max_length=10,
        choices=GENDER_CHOICES
    )

    region = models.ForeignKey(
        Region,
        on_delete=models.SET_NULL,
        null=True,
        blank=True
    )

    def __str__(self):
        return self.username



# ----------------------------
# Institution Model
# ----------------------------
class Institution(models.Model):

    CATEGORY_CHOICES = (
    ('bank', 'Bank'),
    ('microfinance', 'Microfinance'),
    ('insurance', 'Insurance'),
    ('mobile_money', 'Mobile Money'),
    ('fintech', 'FinTech'),
    ('other', 'Other'),
)
    name = models.CharField(max_length=200)

    category = models.CharField(
        max_length=50,
        choices=CATEGORY_CHOICES
    )


    def __str__(self):
        return self.name



# ----------------------------
# fraudreport Model
# ----------------------------
class FraudReport(models.Model):

    FRAUD_TYPES = (
        ('mobile_money', 'Mobile Money Fraud'),
        ('bank_fraud', 'Bank Fraud'),
        ('phishing', 'Phishing Scam'),
        ('investment_scam', 'Investment Scam'),
        ('loan_scam', 'Loan Scam'),
        ('online_scam', 'Online Scam'),
        ('identity_theft', 'Identity Theft'),
        ('crypto_scam', 'Cryptocurrency Scam'),
        ('other', 'Other'),
    )

    STATUS_CHOICES = (
        ('submitted', 'Submitted'),
        ('under_review', 'Under Review'),
        ('investigating', 'Investigating'),
        ('resolved', 'Resolved'),
        ('closed', 'Closed'),
        ('rejected', 'Rejected'),
    )

    PRIORITY_CHOICES = (
        ('low', 'Low'),
        ('medium', 'Medium'),
        ('high', 'High'),
        ('urgent', 'Urgent'),
    )
    SCAM_CHANNELS = (
    ('sms', 'SMS'),
    ('call', 'Phone Call'),
    ('whatsapp', 'WhatsApp'),
    ('facebook', 'Facebook'),
    ('instagram', 'Instagram'),
    ('telegram', 'Telegram'),
    ('email', 'Email'),
    ('website', 'Website'),
    ('other', 'Other'),
)

    scam_channel = models.CharField(
    max_length=30,
    choices=SCAM_CHANNELS,
    default='other'
)
    RECOVERY_STATUS = (
        ('pending', 'Pending'),
        ('recovered', 'Recovered'),
        ('not_recovered', 'Not Recovered'),
    )

    RISK_LEVELS = (
        ('low', 'Low'),
        ('medium', 'Medium'),
        ('high', 'High'),
        ('critical', 'Critical'),
    )

    reference_number = models.UUIDField(
        default=uuid.uuid4,
        editable=False,
        unique=True
    )

    citizen = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='fraud_reports',
        limit_choices_to={'role': 'citizen'}
    )

    institution = models.ForeignKey(
        Institution,
        on_delete=models.CASCADE,
        related_name='fraud_reports'
    )

    title = models.CharField(max_length=255)

    description = models.TextField()

    fraud_type = models.CharField(
        max_length=50,
        choices=FRAUD_TYPES
    )

    amount_lost = models.DecimalField(
        max_digits=15,
        decimal_places=2,
        default=0
    )

    incident_date = models.DateTimeField()

    victim_phone = models.CharField(
        max_length=20
    )

    suspect_phone = models.CharField(
        max_length=20,
        blank=True,
        null=True
    )

    suspect_account = models.CharField(
        max_length=100,
        blank=True,
        null=True
    )

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='submitted'
    )

    priority = models.CharField(
        max_length=20,
        choices=PRIORITY_CHOICES,
        default='medium'
    )

    risk_level = models.CharField(
        max_length=20,
        choices=RISK_LEVELS,
        default='medium'
    )

    recovery_status = models.CharField(
        max_length=20,
        choices=RECOVERY_STATUS,
        default='pending'
    )

    # AI Analysis (optional hackathon feature)
    ai_score = models.FloatField(
        default=0
    )

    ai_assessment = models.TextField(
        blank=True,
        null=True
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    updated_at = models.DateTimeField(
        auto_now=True
    )

    def __str__(self):
        return f"{self.reference_number}"

class Transaction(models.Model):

    report = models.ForeignKey(
        FraudReport,
        on_delete=models.CASCADE,
        related_name='transactions'
    )

    transaction_id = models.CharField(
        max_length=100
    )

    amount = models.DecimalField(
        max_digits=15,
        decimal_places=2
    )

    transaction_date = models.DateTimeField()

    sender_account = models.CharField(
        max_length=100
    )

    receiver_account = models.CharField(
        max_length=100
    )

    institution = models.ForeignKey(
        Institution,
        on_delete=models.SET_NULL,
        null=True,
        blank=True
    )

    def __str__(self):
        return self.transaction_id
# ----------------------------
# Comment Model
# ----------------------------
class Comment(models.Model):

    report = models.ForeignKey(
        FraudReport,
        on_delete=models.CASCADE,
        related_name="comments"
    )


    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE
    )


    citizen = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name="citizen_comments",
        limit_choices_to={'role':'citizen'}
    )


    comment = models.TextField()


    created_at = models.DateTimeField(
        auto_now_add=True
    )


    def __str__(self):
        return f"Comment on {self.report.reference_number}"



# ----------------------------
# Assignment Model
# ----------------------------
class Assignment(models.Model):

    report = models.ForeignKey(
        FraudReport,
        on_delete=models.CASCADE,
        related_name="assignments"
    )


    officer = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name="assigned_complaints",
        limit_choices_to={'role':'bou_officer'}
    )


    assigned_by = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name="complaints_assigned",
        limit_choices_to={'role':'bou_officer'}
    )


    assigned_at = models.DateTimeField(
        auto_now_add=True
    )


    def __str__(self):
        return f"{self.report.reference_number} assigned to {self.officer.username}"

#evidence

class Evidence(models.Model):

    report = models.ForeignKey(
        FraudReport,
        on_delete=models.CASCADE,
        related_name='evidence'
    )

    file = models.FileField(
        upload_to='evidence/'
    )

    description = models.TextField(
        blank=True,
        null=True
    )

    uploaded_by = models.ForeignKey(
        User,
        on_delete=models.CASCADE
    )

    uploaded_at = models.DateTimeField(
        auto_now_add=True
    )

    def __str__(self):
        return f"Evidence for {self.report.reference_number}"
    

class FraudAlert(models.Model):

    title = models.CharField(
        max_length=200
    )

    description = models.TextField()

    created_at = models.DateTimeField(
        auto_now_add=True
    )