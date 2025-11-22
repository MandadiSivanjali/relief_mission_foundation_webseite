from django.shortcuts import render, get_object_or_404, redirect
from .models import Program, GalleryImage, Testimonial
from .forms import VolunteerForm, SponsorForm, ContactForm

def home(request):
    programs = Program.objects.filter(active=True)[:6]
    images = GalleryImage.objects.all().order_by('-uploaded_at')[:6]
    testimonials = Testimonial.objects.filter(visible=True)[:4]
    return render(request, "home.html", {
        'programs': programs,
        'images': images,
        'testimonials': testimonials
    })

def about(request):
    testimonials = Testimonial.objects.filter(visible=True)[:6]
    return render(request, "about.html", {'testimonials': testimonials})

def programs(request):
    programs = Program.objects.filter(active=True)
    return render(request, "programs.html", {'programs': programs})


from django.shortcuts import render, get_object_or_404
from .models import Program

def program_detail(request, slug):
    program = get_object_or_404(Program, slug=slug)
    return render(request, 'program_detail.html', {'program': program})


from django.shortcuts import render
from .models import GalleryImage

def gallery_view(request):
    gallery = GalleryImage.objects.all()  # fetch all images
    return render(request, 'gallery.html', {'gallery': gallery})


def donate(request):
    if request.method == 'POST':
        form = SponsorForm(request.POST)
        if form.is_valid():
            form.save()
            return render(request, "donate_thanks.html")
    else:
        form = SponsorForm()
    return render(request, "donate.html", {'form': form})

def contact(request):
    if request.method == 'POST':
        form = ContactForm(request.POST)
        if form.is_valid():
            form.save()
            return render(request, "contact_thanks.html")
    else:
        form = ContactForm()
    return render(request, "contact.html", {'form': form})

def volunteer(request):
    if request.method == 'POST':
        form = VolunteerForm(request.POST)
        if form.is_valid():
            form.save()
            return render(request, "volunteer_thanks.html")
    else:
        form = VolunteerForm()
    return render(request, "volunteer.html", {'form': form})
