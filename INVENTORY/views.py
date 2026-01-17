from django.shortcuts import render, redirect
from django.http import HttpResponse
from .models import payt
from django.conf import settings
import razorpay
from django.views.decorators.csrf import csrf_exempt


# Create your views here.
def index(request):
    return render(request, 'index.html')
def about(request):
    return render(request, 'about.html')
def blog(request):
    return render(request, 'blog.html')
def blog_single(request):
    return render(request, 'blog-single.html')
def contact(request):
    # return render(request, 'contact.html')
    if request.method == 'POST':
        name = request.POST.get('name')
        email = request.POST.get('email')
        subject = request.POST.get('subject')
        message = request.POST.get('message')

        # Save the contact message to the database
        from .models import contactMessage
        contact_msg = contactMessage(name=name, email=email, subject=subject, message=message)
        contact_msg.save()

        return render(request, 'contact.html', {'success': True})
    else:
        return render(request, 'contact.html')
def services(request):
    return render(request, 'services.html')
def car(request):
    return render(request, 'car.html')

from django.contrib.auth.decorators import login_required
@login_required
def car_single(request):
    return render(request, 'car_single.html')
from django.contrib.auth.decorators import login_required
@login_required
def pricing(request):
    return render(request, 'pricing.html')

from django.contrib import messages
from django.contrib.auth import authenticate, login, logout

from django.contrib.auth.models import User
def signup(request):
    if request.method == "POST":
        username = request.POST.get("username")
        email = request.POST.get("email")
        password = request.POST.get("password")

        if User.objects.filter(username=username).exists():
            messages.error(request, "Username already taken!")
            return redirect("signup")

        user = User.objects.create_user(username=username, email=email, password=password)
        user.save()
        messages.success(request, "Account created successfully!")
        return redirect("signup")

    return render(request, "signup.html")
def user_login(request):
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")

        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)
            return redirect("pricing")
        else:
            messages.error(request, "Invalid credentials!")
            return redirect("signup")

    return render(request, "signup.html")
def user_logout(request):
    logout(request)
    return redirect("index")
def book_car(request):
    return render(request, 'book-car.html')
def booking_success(request):
    return render(request, 'booking-success.html')
from django.shortcuts import render
from django.http import HttpResponse
@login_required
def rent_car(request):
    if request.method == "POST":
        name = request.POST.get("name")
        email = request.POST.get("email")
        phone = request.POST.get("phone")
        pickup = request.POST.get("pickup")
        destination = request.POST.get("destination")
        date = request.POST.get("pickup_date")
        time = request.POST.get("hour")
        from .models import CarBooking
        booking = CarBooking(
            name=name,
            email=email,
            contact=phone,
            pickuplocation=pickup,
            destinationlocation=destination,
            date=date,
            time=time
        )
        booking.save()
        return redirect("option")
    return render(request, "rent_car.html")


def option(request):
    return render(request, 'option.html')
def pay_view(request):
    return render(request, 'payment.html')
def upi(request):
    return render(request, 'upi.html')
def cod_success(request):
    return render(request, 'cod_success.html')
def payment(request):
    if request.method == 'POST':
       u=payt()
       u.Card= request.POST['a1']
       u.number= request.POST['a2']
       u.EXP=request.POST['a3']
       u.cvv=request.POST['a4']
       u.save()
    return render(request, 'payconfirm.html')
def payconfirm(request):
    return render(request, 'payconfirm.html')
# Razorpay UPI Payment Integration
def upi(request):
    if request.method == "POST":
        amount = 50000  # in paise (INR 500)
        currency = 'INR'
        receipt = 'order_rcptid_11'
        notes = {'Shipping address': 'Mumbai, Maharashtra, India'}

        client = razorpay.Client(auth=(settings.RAZORPAY_KEY_ID, settings.RAZORPAY_KEY_SECRET))
        order = client.order.create({
            'amount': amount,
            'currency': currency,
            'receipt': receipt,
            'notes': notes,
            'payment_capture': 1
        })

        context = {
            'order_id': order['id'],
            'amount': amount,
            'razorpay_key': settings.RAZORPAY_KEY_ID
        }
        return render(request, "upi.html", context)
    return HttpResponse("Invalid request method", status=405)

@csrf_exempt
def callback(request):
    # You can add payment verification logic here if needed
    return render(request, "sucess.html")  # change to match your template name