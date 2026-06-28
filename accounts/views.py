from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib import messages

from .forms import RegistrationForm


def home(request):
    return render(request, 'accounts/home.html')
from django.http import HttpResponse
from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login
from django.contrib import messages


from django.http import HttpResponse
from django.urls import reverse



def login_view(request):

    if request.method == "POST":

        username = request.POST['username']
        password = request.POST['password']


        user = authenticate(
            request,
            username=username,
            password=password
        )


        if user is not None:


            # Login user
            login(request, user)


            # Superusers always go to admin
            if user.is_superuser:

                return HttpResponse("""
                    <script>
                        window.top.location.href = "/admin/";
                    </script>
                """)



            # BOU officers and system admins
            elif user.role in ['bou_officer', 'admin']:

                user.is_staff = True
                user.save()


                return HttpResponse("""
                    <script>
                        window.top.location.href = "/admin/";
                    </script>
                """)



            # Citizens go to citizen dashboard
            elif user.role == 'citizen':

                url = reverse(
                    'citizen_dashboard'
                )


                return HttpResponse(f"""
                    <script>
                        window.top.location.href = "{url}";
                    </script>
                """)



        else:

            messages.error(
                request,
                "Invalid username or password"
            )



    return render(
        request,
        'accounts/login.html'
    )
def logout_view(request):

    logout(request)

    return redirect('home')


def register_view(request):

    if request.method == "POST":

        form = RegistrationForm(request.POST)


        if form.is_valid():

            user = form.save(commit=False)

            # Force every public registration to be citizen
            user.role = 'citizen'

            user.save()


            login(
                request,
                user
            )


            messages.success(
                request,
                "Registration successful. Welcome to the Citizen Portal!"
            )


            return redirect('login')


        else:

            messages.error(
                request,
                "Registration failed. Please correct the errors below."
            )


    else:

        form = RegistrationForm()



    return render(
        request,
        'accounts/register.html',
        {
            'form': form
        }
    )
from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.db.models import Sum

from .models import FraudReport, Evidence, Comment, Assignment
from .forms import FraudReportForm, ProfileForm

from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.db.models import Prefetch

from .models import (
    FraudReport,
    Evidence,
    Comment,
    Assignment,
    Transaction
)

from .forms import FraudReportForm, ProfileForm
@login_required
def citizen_dashboard(request):

    # Only citizens can access this dashboard
    if request.user.role != 'citizen':
        return redirect('home')


    # Get all reports belonging to logged-in citizen
    complaints = FraudReport.objects.filter(
        citizen=request.user
    )


    # Dashboard statistics
    total_reports = complaints.count()


    pending_reports = complaints.filter(
        status='submitted'
    ).count()


    review_reports = complaints.filter(
        status='under_review'
    ).count()


    investigating_reports = complaints.filter(
        status='investigating'
    ).count()


    resolved_reports = complaints.filter(
        status='resolved'
    ).count()


    # Total money lost
    total_loss = complaints.aggregate(
        total=Sum('amount_lost')
    )['total'] or 0



    # Latest complaints
    recent_reports = complaints.order_by(
        '-created_at'
    )[:5]



    # Evidence uploaded by citizen
    evidence_count = Evidence.objects.filter(
        uploaded_by=request.user
    ).count()



    # Recent communication/comments
    recent_comments = Comment.objects.filter(
        citizen=request.user
    ).select_related(
        'report'
    ).order_by(
        '-created_at'
    )[:5]



    # Assigned officers handling cases
    assignments = Assignment.objects.filter(
        report__citizen=request.user
    ).select_related(
        'officer',
        'report'
    ).order_by(
        '-assigned_at'
    )[:5]



    context = {

        'user': request.user,


        # Statistics
        'total_reports': total_reports,
        'pending_reports': pending_reports,
        'review_reports': review_reports,
        'investigating_reports': investigating_reports,
        'resolved_reports': resolved_reports,
        'total_loss': total_loss,


        # Tables / cards
        'recent_reports': recent_reports,
        'evidence_count': evidence_count,
        'recent_comments': recent_comments,
        'assignments': assignments,

    }


    return render(
        request,
        'accounts/citizen_dashboard.html',
        context
    )

@login_required
def submit_complaint(request):

    if request.user.role != 'citizen':
        messages.error(
            request,
            "Only citizens can submit fraud reports."
        )
        return redirect('home')


    if request.method == "POST":

        form = FraudReportForm(
            request.POST,
            request.FILES
        )


        if form.is_valid():

            report = form.save(
                commit=False
            )


            # attach citizen
            report.citizen = request.user


            # initial values
            report.status = 'submitted'
            report.priority = 'medium'
            report.risk_level = 'medium'


            report.save()



            # Save uploaded evidence
            files = request.FILES.getlist(
                'evidence'
            )


            for file in files:

                Evidence.objects.create(
                    report=report,
                    file=file,
                    uploaded_by=request.user
                )



            messages.success(
                request,
                f"Fraud report submitted successfully. Reference: {report.reference_number}"
            )


            return redirect(
                'citizen_dashboard'
            )


        else:

            messages.error(
                request,
                "Please correct the errors below."
            )


    else:

        form = FraudReportForm()



    return render(
        request,
        'accounts/submit.html',
        {
            'form': form
        }
    )
@login_required
def my_complaints(request):

    if request.user.role != 'citizen':
        return redirect('home')



    complaints = FraudReport.objects.filter(
        citizen=request.user
    ).prefetch_related(

        'comments',

        'evidence',

        'transactions',

        'assignments__officer'

    ).select_related(

        'institution'

    ).order_by(
        '-created_at'
    )



    return render(
        request,
        'accounts/mycomplaints.html',
        {
            'complaints': complaints
        }
    )




@login_required
def edit_profile(request):


    if request.method == "POST":

        form = ProfileForm(
            request.POST,
            instance=request.user
        )


        if form.is_valid():

            form.save()


            messages.success(
                request,
                "Profile updated successfully."
            )


            return redirect(
                'citizen_dashboard'
            )


        else:

            messages.error(
                request,
                "Please correct the errors."
            )


    else:

        form = ProfileForm(
            instance=request.user
        )



    return render(
        request,
        'accounts/edit_profile.html',
        {
            'form': form
        }
    )
