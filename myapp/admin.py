from django.contrib import admin
from . models import *
# Register your models here.


admin.site.register(Banner)
admin.site.register(Service)
admin.site.register(Collection)
admin.site.register(FreshArrival)
admin.site.register(GalleryItem)
admin.site.register(Testimonial)
admin.site.register(WhyChoose)

# About us page 

admin.site.register(Aboutus_Banner)
admin.site.register(Aboutus_Cards)
admin.site.register(Aboutus_Offer_Card)
admin.site.register(Aboutus_Testimonial)


# Contact Us PAge 

admin.site.register(Contactus_Banner)

# Gallery Section 

class DesignImageInline(admin.TabularInline):
    model = DesignImage
    extra = 1

@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    inlines = [DesignImageInline]

admin.site.register(DesignImage)
admin.site.register(Collections_Banner)

admin.site.register(Collection_cards)

@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ['name', 'category', 'price']

# Custom Order models section

admin.site.register(Custom_Order_Banner)

@admin.register(EmbroideryBenefit)
class EmbroideryBenefitAdmin(admin.ModelAdmin):
    list_display = ['title']

@admin.register(CreationStep)
class CreationStepAdmin(admin.ModelAdmin):
    list_display = ['step_number', 'title']

admin.site.register(PortfolioItem)


# SVV Academy sections 

admin.site.register(Academy_Banner)

@admin.register(AcademyStat)
class AcademyStatAdmin(admin.ModelAdmin):
    list_display = ['number', 'label', 'order']

admin.site.register(Course)
admin.site.register(StudentBenefit)
admin.site.register(Student_review)

from django.contrib import admin
from .models import SuccessStory, CareerOpportunity, ContactInfo


@admin.register(SuccessStory)
class SuccessStoryAdmin(admin.ModelAdmin):
    list_display = ("student_name", "course_name")


@admin.register(CareerOpportunity)
class CareerOpportunityAdmin(admin.ModelAdmin):
    list_display = ("title",)


@admin.register(ContactInfo)
class ContactInfoAdmin(admin.ModelAdmin):
    list_display = ("title", "subtitle", "value", "icon")

admin.site.register(AcademyEnvironment)

@admin.register(FacilityFeature)
class FacilityFeatureAdmin(admin.ModelAdmin):
    list_display = ("title", "description")




@admin.register(Enrollment)
class EnrollmentAdmin(admin.ModelAdmin):
    list_display = ['name', 'email', 'course', 'mode', 'start_date']