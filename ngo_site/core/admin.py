from django.contrib import admin
from django.utils.html import format_html
from .models import Program, GalleryImage, Testimonial, Volunteer, Sponsor, ContactMessage

# ------------------------------
# Program Admin
# ------------------------------
@admin.register(Program)
class ProgramAdmin(admin.ModelAdmin):
    list_display = ('title', 'active', 'created_at', 'image_tag')
    prepopulated_fields = {'slug': ('title',)}
    list_filter = ('active', 'created_at')
    search_fields = ('title', 'short_desc', 'description')

    # Thumbnail for image
    def image_tag(self, obj):
        if obj.image:
            return format_html('<img src="{}" style="width:80px;height:auto;border-radius:4px;" />', obj.image.url)
        return "-"
    image_tag.short_description = 'Image'

# ------------------------------
# Gallery Admin
# ------------------------------
@admin.register(GalleryImage)
class GalleryImageAdmin(admin.ModelAdmin):
    list_display = ('title', 'uploaded_at', 'image_tag')
    search_fields = ('title', 'caption')
    
    def image_tag(self, obj):
        if obj.image:
            return format_html('<img src="{}" style="width:80px;height:auto;border-radius:4px;" />', obj.image.url)
        return "-"
    image_tag.short_description = 'Image'

# ------------------------------
# Testimonial Admin
# ------------------------------
@admin.register(Testimonial)
class TestimonialAdmin(admin.ModelAdmin):
    list_display = ('name', 'role', 'visible', 'created_at', 'photo_tag')
    list_filter = ('visible', 'created_at')
    search_fields = ('name', 'role', 'message')
    
    def photo_tag(self, obj):
        if obj.photo:
            return format_html('<img src="{}" style="width:60px;height:auto;border-radius:50%;" />', obj.photo.url)
        return "-"
    photo_tag.short_description = 'Photo'

# ------------------------------
# Volunteer Admin
# ------------------------------
@admin.register(Volunteer)
class VolunteerAdmin(admin.ModelAdmin):
    list_display = ('name', 'email', 'phone', 'approved', 'created_at')
    list_filter = ('approved', 'created_at')
    search_fields = ('name', 'email', 'phone', 'message')

# ------------------------------
# Sponsor Admin
# ------------------------------
@admin.register(Sponsor)
class SponsorAdmin(admin.ModelAdmin):
    list_display = ('name', 'email', 'amount', 'created_at')
    search_fields = ('name', 'email', 'message')

# ------------------------------
# ContactMessage Admin
# ------------------------------
@admin.register(ContactMessage)
class ContactMessageAdmin(admin.ModelAdmin):
    list_display = ('name', 'email', 'subject', 'created_at')
    search_fields = ('name', 'email', 'subject', 'message')
