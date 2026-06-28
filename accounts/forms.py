from django import forms
from django.contrib.auth.forms import UserCreationForm

from .models import User



class RegistrationForm(UserCreationForm):

    class Meta:

        model = User

        fields = [
            'username',
            'email',
            'gender',
            'region',
            'password1',
            'password2'
        ]
        from django import forms
from .models import FraudReport, User



class FraudReportForm(forms.ModelForm):

    class Meta:

        model = FraudReport

        fields = [
           'institution',
            'title',
            'description',
            'fraud_type',
            'amount_lost',
            'incident_date',
            'victim_phone',
            'suspect_phone',
            'suspect_account',
            'scam_channel',
        ]


from .models import Evidence

class EvidenceForm(forms.ModelForm):

    class Meta:
        model = Evidence
        fields = ['file', 'description']

class ProfileForm(forms.ModelForm):

    class Meta:

        model = User

        fields = [
            'first_name',
            'last_name',
            'email',
            'gender',
            'region'
        ]