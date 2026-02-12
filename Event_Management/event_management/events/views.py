from django.shortcuts import render, redirect
from django.core.mail import EmailMultiAlternatives
from django.contrib import messages
from django.contrib.auth import authenticate, login
from django.contrib.auth.models import User
from django.conf import settings

from .models import EventBooking


# ================= HOME & STATIC PAGES =================

def home(request):
    return render(request, 'index.html')

def about(request):
    return render(request, 'about.html')

def contact(request):
    return render(request, 'contact.html')

def birthday_detail(request):
    return render(request, 'birthday_detail.html')

def wedding_detail(request):
    return render(request, 'wedding details.html')

def naming(request):
    return render(request, 'naming.html')

def conference(request):
    return render(request, 'conference.html')

def bachpart(request):
    return render(request, 'bachpart.html')

def party(request):
    return render(request, 'party.html')

def confirmation(request):
    return render(request, 'confirmation.html')

def payment_success(request):
    return render(request, 'payment_success.html')


# ================= AUTHENTICATION =================

def signup(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        email = request.POST.get('email')
        password = request.POST.get('password')

        if User.objects.filter(username=username).exists():
            return render(request, 'signup.html', {'error': 'Username already exists'})

        user = User.objects.create_user(
            username=username,
            email=email,
            password=password
        )
        login(request, user)
        return redirect('signin')

    return render(request, 'signup.html')


def signin(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(request, username=username, password=password)
        if user:
            login(request, user)
            return render(request, 'booking.html')
        else:
            return render(request, 'signin.html', {'error': 'Invalid username or password'})

    return render(request, 'signin.html')


# ================= EMAIL FUNCTION =================

def send_email_notification(name, email, event_date, details, venue, budget):
    subject = "Event Booking Confirmation"
    from_email = settings.EMAIL_HOST_USER
    to = [email]

    text_content = f"""
    Hello {name},

    Your event booking has been confirmed.

    Event Date: {event_date}
    Venue: {venue}
    Budget: {budget}
    Details: {details}

    Thank you!
    """

    html_content = f"""
    <h3>Hello {name},</h3>
    <p>Your event booking has been confirmed.</p>
    <ul>
        <li><b>Event Date:</b> {event_date}</li>
        <li><b>Venue:</b> {venue}</li>
        <li><b>Budget:</b> {budget}</li>
        <li><b>Details:</b> {details}</li>
    </ul>
    <p>Thank you!</p>
    """

    msg = EmailMultiAlternatives(subject, text_content, from_email, to)
    msg.attach_alternative(html_content, "text/html")
    msg.send()


# ================= EVENT BOOKING =================

def book_event(request, event_slug):
    if request.method == "POST":
        name = request.POST.get('name')
        email = request.POST.get('email')
        event_date = request.POST.get('date')
        details = request.POST.get('details')
        venue = request.POST.get('venue')
        budget = request.POST.get('budget')

        EventBooking.objects.create(
            name=name,
            email=email,
            event_date=event_date,
            details=details,
            venue=venue,
            budget=budget
        )

        send_email_notification(name, email, event_date, details, venue, budget)

        messages.success(request, "Event booked successfully. Confirmation email sent.")
        return redirect('confirmation')

    return render(request, 'booking.html')
