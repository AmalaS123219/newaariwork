from django.shortcuts import render
from .models import *
from django.contrib.auth.decorators import login_required

from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login
from django.contrib import messages

def signup_view(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        email = request.POST.get('email')
        mobile = request.POST.get('mobile')
        password = request.POST.get('password')

        if User.objects.filter(username=email).exists():
            messages.error(request, "Email already registered.")
        else:
            user = User.objects.create_user(username=email, email=email, password=password, first_name=name)
            login(request, user)
            messages.success(request, "Account created successfully!")
            return redirect('home')  # or wherever you want to land
    return render(request, 'myapp/signup.html')


def login_view(request):
    if request.method == 'POST':
        email = request.POST.get('email')
        password = request.POST.get('password')
        user = authenticate(request, username=email, password=password)
        if user:
            login(request, user)
            return redirect('home')
        else:
            messages.error(request, "Invalid credentials.")
    return render(request, 'myapp/login.html')


from django.contrib.auth import logout

def logout_view(request):
    logout(request)
    return redirect('login')




def Home(request):
    banners = Banner.objects.all()
    services = Service.objects.all().order_by("order")
    collections = Collection.objects.all()
    fresh_arrivals = FreshArrival.objects.all().order_by('-created_at')
    gallery_items = GalleryItem.objects.all()[:6]
    testimonials = Testimonial.objects.all()
    whychoose_items = WhyChoose.objects.all()

    return render(request, "myapp/home.html", {
        "banners": banners,
        "services":services,
        "collections":collections,
        "fresh_arrivals":fresh_arrivals,
        "gallery_items":gallery_items,
        "testimonials": testimonials,
        "whychoose_items": whychoose_items,

        })



def aboutus(request):
    about_banners = Aboutus_Banner.objects.all()
    about_cards = Aboutus_Cards.objects.all()
    offers = Service.objects.all().order_by("order")
    about_testimonial = Aboutus_Testimonial.objects.all()

    return render(request, 'myapp/aboutus.html',{
        'about_banners':about_banners,
        'about_cards':about_cards,
        'offers':offers,
        'about_testimonial':about_testimonial,
    } )


from django.core.mail import send_mail
from django.shortcuts import render, redirect
from .models import Contactus_Banner
from django.conf import settings
from django.core.mail import send_mail
from django.conf import settings
from django.shortcuts import render, redirect
from django.contrib import messages  # for success message

def contactus(request):
    about_banners = Contactus_Banner.objects.all()

    if request.method == 'POST':
        name = request.POST.get('name')
        email = request.POST.get('email')
        phone = request.POST.get('phone', '')
        service = request.POST.get('service', 'General Inquiry')
        subject_input = request.POST.get('subject')
        message = request.POST.get('message')

        # Compose email subject & body
        subject = f"New Contact Form Submission: {subject_input}"
        body = f"""
        📩 New Contact Form Submission

        Name: {name}
        Email: {email}
        Phone: {phone}
        Service: {service}

        Message:
        {message}
        """

        try:
            send_mail(
                subject,
                body,
                settings.DEFAULT_FROM_EMAIL,
                [settings.ADMIN_EMAIL],
                fail_silently=False,
            )
            messages.success(request, "Your message has been sent successfully! ✅")
            return redirect('contact_us')  
        except Exception as e:
            messages.error(request, f"Failed to send message. Error: {e}")

    return render(request, 'myapp/contactus.html', {
        'about_banners': about_banners,
    })



def gallery_view(request):
    categories = Category.objects.prefetch_related('images').all()
    
    return render(request, 'myapp/gallery.html', {'categories': categories})


@login_required(login_url='login')
def collections(request):
    collection = Collections_Banner.objects.all()
    cards = Collection_cards.objects.all()
    products = Product.objects.all()
    categories = ['basic', 'medium', 'premium']
    steps = CreationStep.objects.all()


    for product in products:
        product.feature_list = product.features.split(',') if product.features else []

    return render(request, 'myapp/collection.html',{
        "collection":collection,
        "cards":cards,
        "products":products,
        "categories":categories,
        'steps':steps,
    })

from django.core.mail import send_mail
from django.conf import settings
from django.shortcuts import render
from .models import Custom_Order_Banner, EmbroideryBenefit, CreationStep, PortfolioItem

@login_required(login_url='login')
def custom_orders(request):
    banners = Custom_Order_Banner.objects.all()
    benefits = EmbroideryBenefit.objects.all()
    steps = CreationStep.objects.all()
    portfolio = PortfolioItem.objects.all()

    if request.method == 'POST':
        name = request.POST.get('name')
        email = request.POST.get('email')
        phone = request.POST.get('phone')
        location = request.POST.get('location')
        garment_type = request.POST.get('garment_type')
        fabric_type = request.POST.get('fabric_type')
        colors = request.POST.get('colors')
        occasion = request.POST.get('occasion')
        embroidery_style = request.POST.getlist('embroidery_style')
        budget = request.POST.get('budget')
        delivery_date = request.POST.get('delivery_date')
        notes = request.POST.get('notes')

        # Compose email content
        message = f"""
        New Custom Order Received:

        Name: {name}
        Email: {email}
        Phone: {phone}
        Location: {location}

        Garment Type: {garment_type}
        Fabric Type: {fabric_type}
        Preferred Colors: {colors}
        Occasion: {occasion}

        Embroidery Style: {', '.join(embroidery_style)}
        Budget: ₹{budget}
        Delivery Date: {delivery_date}

        Additional Notes:
        {notes}
        """

        send_mail(
            subject='New Custom Order Submission',
            message=message,
            from_email=settings.DEFAULT_FROM_EMAIL,
            recipient_list=[settings.ADMIN_EMAIL],  # ✅ dynamically fetched
            fail_silently=False,
        )

    return render(request, 'myapp/custom_orders.html', {
        'banners': banners,
        'benefits': benefits,
        'steps': steps,
        'portfolio': portfolio,
    })



from .models import SuccessStory, CareerOpportunity, ContactInfo

def svv_academy(request):
    banner = Academy_Banner.objects.all()
    stats = AcademyStat.objects.all()
    courses = Course.objects.all()
    benefits = StudentBenefit.objects.all()
    review = Student_review.objects.all()
    stories = SuccessStory.objects.all()
    careers = CareerOpportunity.objects.all()
    contacts = ContactInfo.objects.all()
    environment_images = AcademyEnvironment.objects.all()
    features = FacilityFeature.objects.all()



    for t in review:
        t.stars = range(t.rating)

    return render(request, 'myapp/academy.html',{
        'banner': banner,
        'stats': stats,
        'courses': courses,
        'benefits': benefits,
        'review': review,
        'stories': stories,
        'careers': careers,
        'contacts': contacts,
        "environment_images": environment_images,
        "features": features,
        
    })



def enroll_view(request):
    success = False
    if request.method == 'POST':
        name = request.POST.get('name')
        email = request.POST.get('email')
        mobile = request.POST.get('mobile')
        course = request.POST.get('course')
        mode = request.POST.get('mode')
        start_date = request.POST.get('start_date')
        notes = request.POST.get('notes')

        Enrollment.objects.create(
            name=name, email=email, mobile=mobile,
            course=course, mode=mode, start_date=start_date,
            notes=notes
        )

        message = f"""
        New Enrollment Received:

        Name: {name}
        Email: {email}
        Mobile: {mobile}
        Course: {course}
        Mode: {mode}
        Preferred Start Date: {start_date}

        Notes:
        {notes}
        """

        send_mail(
            subject='New Enrollment Submission',
            message=message,
            from_email=settings.DEFAULT_FROM_EMAIL,
            recipient_list=[settings.ADMIN_EMAIL],
            fail_silently=False,
        )

        success = True

    return render(request, 'myapp/enroll.html', {'success': success})
