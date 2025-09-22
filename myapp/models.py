from django.db import models

# Create your models here.
# Home Section Models 

from django.db import models

class Banner(models.Model):
    title_text = models.CharField(max_length=255)      # h1 tag
    subtitle_text = models.CharField(max_length=255)   # h4 tag
    small_text = models.CharField(max_length=255)      # p tag
    banner_image = models.ImageField(upload_to="banners/", null=True, blank=True)  # image
    banner_video = models.FileField(upload_to="banners/videos/", blank=True, null=True) 
    explore_link = models.URLField(blank=True, null=True)
    custom_link = models.URLField(blank=True, null=True)

    def __str__(self):
        return self.title_text

class Service(models.Model):
    title = models.CharField(max_length=150)       # h2 tag
    description = models.TextField()               # p tag
    icon = models.ImageField(upload_to="services/icons/")  # icon image
    order = models.PositiveIntegerField(default=0) # for sorting

    def __str__(self):
        return self.title


class Collection(models.Model):
    PLAN_CHOICES = [
        ("basic", "Basic"),
        ("standard", "Standard"),
        ("premium", "Premium"),
    ]

    title = models.CharField(max_length=255)
    description = models.TextField(blank=True, null=True)
    image = models.ImageField(upload_to="collections/")
    link = models.URLField(blank=True, null=True)
    plan_type = models.CharField(max_length=20, choices=PLAN_CHOICES, default="basic")  

    def __str__(self):
        return self.title

    @property
    def icon(self):
        """Return different icon for each plan."""
        icons = {
            "basic": "🌸",      # Example for Basic
            "standard": "⭐",   # Example for Standard
            "premium": "👑",   # Example for Premium
        }
        return icons.get(self.plan_type, "✨")  

class FreshArrival(models.Model):
    title = models.CharField(max_length=255, blank=True, null=True)  # optional text
    image = models.ImageField(upload_to="fresh_arrivals/")
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title if self.title else f"Fresh Arrival {self.id}"


# models.py
from django.db import models

class GalleryItem(models.Model):
    title = models.CharField(max_length=100, blank=True, null=True)
    image = models.ImageField(upload_to="gallery/")
    category = models.CharField(max_length=50, blank=True, null=True)  # optional
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title or "Gallery Item"


class Testimonial(models.Model):
    name = models.CharField(max_length=100)
    message = models.TextField()
    rating = models.FloatField(default=5.0)
    image = models.ImageField(upload_to="testimonials/")
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name
    

class WhyChoose(models.Model):
    title = models.CharField(max_length=100)
    description = models.TextField()
    icon = models.ImageField(upload_to='icons', null=True)

    def __str__(self):
        return self.title



# ABOUT US SECTION 

class Aboutus_Banner(models.Model):
    title_text = models.CharField(max_length=255)      # h1 tag
    subtitle_text = models.CharField(max_length=255)   # h4 tag
    small_text = models.CharField(max_length=255, null=True, blank=True)      # p tag
    banner_image = models.ImageField(upload_to="banners/", null=True, blank=True)  # image
    banner_video = models.FileField(upload_to="banners/videos/", blank=True, null=True) 
    explore_link = models.URLField(blank=True, null=True)
    custom_link = models.URLField(blank=True, null=True)

    def __str__(self):
        return self.title_text
    
class Aboutus_Cards(models.Model):
    title = models.CharField(max_length=100)
    description = models.TextField()
    icon = models.ImageField(upload_to='icons', null=True)

    def __str__(self):
        return self.title
    
class Aboutus_Offer_Card(models.Model):
    title = models.CharField(max_length=150)       # h2 tag
    description = models.TextField()               # p tag
    icon = models.ImageField(upload_to="services/icons/")  # icon image
    order = models.PositiveIntegerField(default=0) # for sorting

    def __str__(self):
        return self.title
    
class Aboutus_Testimonial(models.Model):
    name = models.CharField(max_length=100)
    message = models.TextField()
    image = models.ImageField(upload_to="testimonials/")
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name
    

# ABOUT US SECTION 

class Contactus_Banner(models.Model):
    title_text = models.CharField(max_length=255)      # h1 tag
    subtitle_text = models.CharField(max_length=255)   # h4 tag
    banner_image = models.ImageField(upload_to="banners/", null=True, blank=True)  # image
    banner_video = models.FileField(upload_to="banners/videos/", blank=True, null=True) 

    def __str__(self):
        return self.title_text
    

# Gallery Section 

class Category(models.Model):
    icons = models.ImageField(upload_to="icons", null=True, blank=True)
    name = models.CharField(max_length=100)

    def __str__(self):
        return self.name

class DesignImage(models.Model):
    category = models.ForeignKey(Category, on_delete=models.CASCADE, related_name='images')
    image = models.ImageField(upload_to='designs/')
    description = models.TextField(blank=True)

    def __str__(self):
        return f"{self.category.name} - {self.id}"



        # Collection Page models 

class Collections_Banner(models.Model):
    title_text = models.CharField(max_length=255)      # h1 tag
    subtitle_text = models.CharField(max_length=255)   # h4 tag
    small_text = models.CharField(max_length=255, null=True, blank=True)      # p tag
    banner_image = models.ImageField(upload_to="banners/", null=True, blank=True)  # image
    banner_video = models.FileField(upload_to="banners/videos/", blank=True, null=True) 
    explore_link = models.URLField(blank=True, null=True)
    custom_link = models.URLField(blank=True, null=True)

    def __str__(self):
        return self.title_text

class Collection_cards(models.Model):
    CATEGORY_CHOICES = [
        ('basic', 'Basic'),
        ('medium', 'Medium'),
        ('premium', 'Premium'),
    ]
    icon = models.ImageField(upload_to='icons/', null=True)
    title = models.CharField(max_length=100)
    tagline = models.CharField(max_length=200)
    features = models.TextField(help_text="Use comma to separate features")
    category = models.CharField(max_length=10, choices=CATEGORY_CHOICES)
    button_text = models.CharField(max_length=50)
    button_link = models.URLField(null=True, blank=True)

    def get_features_list(self):
        return [f.strip() for f in self.features.split(',')]

class Product(models.Model):
    CATEGORY_CHOICES = [
        ('basic', 'Basic'),
        ('medium', 'Medium'),
        ('premium', 'Premium'),
    ]
    name = models.CharField(max_length=100)
    price = models.CharField(max_length=100, null=True)
    features = models.TextField(help_text="Comma-separated features")
    category = models.CharField(max_length=10, choices=CATEGORY_CHOICES)
    description = models.TextField(null=True, blank=True)
    image = models.ImageField(upload_to='products/')



# Custom Oders Page Models 
class Custom_Order_Banner(models.Model):
    title_text = models.CharField(max_length=255)      # h1 tag
    subtitle_text = models.CharField(max_length=255)   # h4 tag
    small_text = models.CharField(max_length=255, null=True, blank=True)      # p tag
    banner_image = models.ImageField(upload_to="banners/", null=True, blank=True)  # image
    banner_video = models.FileField(upload_to="banners/videos/", blank=True, null=True) 
    explore_link = models.URLField(blank=True, null=True)
    custom_link = models.URLField(blank=True, null=True)

    def __str__(self):
        return self.title_text

class EmbroideryBenefit(models.Model):
    title = models.CharField(max_length=100)
    description = models.TextField()
    icon = models.ImageField(upload_to='icons/')

class CreationStep(models.Model):
    step_number = models.PositiveIntegerField()
    title = models.CharField(max_length=100)
    description = models.TextField()
    icon = models.ImageField(upload_to='step_icons/')  # Upload icons like speech bubble, pencil, hand, box

    class Meta:
        ordering = ['step_number']


class PortfolioItem(models.Model):
    image = models.ImageField(upload_to='portfolio/')


# SVV Academy pages models section 

class Academy_Banner(models.Model):
    title_text = models.CharField(max_length=255)      # h1 tag
    subtitle_text = models.CharField(max_length=255)   # h4 tag
    small_text = models.CharField(max_length=255, null=True, blank=True)      # p tag
    banner_image = models.ImageField(upload_to="banners/", null=True, blank=True)  # image
    banner_video = models.FileField(upload_to="banners/videos/", blank=True, null=True) 
    explore_link = models.URLField(blank=True, null=True)
    custom_link = models.URLField(blank=True, null=True)

    def __str__(self):
        return self.title_text
    
class AcademyStat(models.Model):
    number = models.CharField(max_length=20)
    label = models.CharField(max_length=100)  
    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ['order']

from django.db import models

class Course(models.Model):
    title = models.CharField(max_length=200)
    price = models.DecimalField(max_digits=8, decimal_places=2)
    duration = models.CharField(max_length=50, help_text="e.g. 4 Weeks")
    schedule = models.CharField(max_length=100, help_text="e.g. Mon–Wed–Fri, 10 AM – 12 PM")
    description = models.TextField()
    features = models.TextField(help_text="Comma separated features")
    image = models.ImageField(upload_to="courses/")

    def feature_list(self):
        return [f.strip() for f in self.features.split(",")]

    def __str__(self):
        return self.title


class StudentBenefit(models.Model):
    title = models.CharField(max_length=100)
    icon = models.ImageField(upload_to='icons/', null=True)
    description = models.CharField(max_length=255)

    def __str__(self):
        return self.title


class Student_review(models.Model):
    student_name = models.CharField(max_length=100)
    student_image = models.ImageField(upload_to="testimonials/")
    rating = models.PositiveSmallIntegerField(default=5)
    feedback = models.TextField()

    def __str__(self):
        return self.student_name



# success stories 
class SuccessStory(models.Model):
    student_name = models.CharField(max_length=100)
    course_name = models.CharField(max_length=100)
    feedback = models.TextField()
    student_image = models.ImageField(upload_to="success_stories/")

    def __str__(self):
        return f"{self.student_name} ({self.course_name})"


class CareerOpportunity(models.Model):
    title = models.CharField(max_length=200)

    def __str__(self):
        return self.title


class ContactInfo(models.Model):
    title = models.CharField(max_length=50)
    subtitle = models.CharField(max_length=100)
    value = models.CharField(max_length=200)
    highlight = models.CharField(max_length=100, blank=True, null=True)
    icon = models.CharField(max_length=50, help_text="Font Awesome Icon name (phone, alarm-clock, geo-alt)")

    def __str__(self):
        return self.title



# Our Facility 

class AcademyEnvironment(models.Model):
    image = models.ImageField(upload_to="academy/environment/")
    caption = models.CharField(max_length=255, blank=True)

    def __str__(self):
        return self.caption if self.caption else f"Environment Image {self.id}"


class FacilityFeature(models.Model):
    icon = models.ImageField(upload_to='icon/', null=True)
    title = models.CharField(max_length=100)
    description = models.TextField()

    def __str__(self):
        return self.title




class Enrollment(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    mobile = models.CharField(max_length=20)
    course = models.CharField(max_length=100)
    mode = models.CharField(max_length=10)  # Online / Offline
    start_date = models.DateField()
    notes = models.TextField(blank=True)
    submitted_at = models.DateTimeField(auto_now_add=True)
