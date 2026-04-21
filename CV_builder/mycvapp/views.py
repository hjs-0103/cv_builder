import io
from django.shortcuts import render
from .models import Profiles
from django.shortcuts import redirect
from xhtml2pdf import pisa
from django.template.loader import get_template
from django.http import HttpResponse


# Create your views here.
def form(request):
    if request.method == 'POST':
        user_name = request.POST.get('user_name')
        user_email = request.POST.get('user_email')
        user_phone = request.POST.get('user_phone')
        user_degree = request.POST.get('user_degree')
        user_school = request.POST.get('user_school')
        user_university = request.POST.get('user_university')
        user_summary = request.POST.get('user_summary')
        user_previous_work = request.POST.get('user_previous_work')
        user_skills = request.POST.get('user_skills')

        profile = Profiles(
            user_name=user_name,
            user_email=user_email,
            user_phone=user_phone,
            user_degree=user_degree,
            user_school=user_school,
            user_university=user_university,
            user_summary=user_summary,
            user_previous_work=user_previous_work,
            user_skills=user_skills
        )
        profile.save()
        return redirect('dashboard')
    return render(request, 'mycvapp/modern_create_profile.html')

def resume(request,id):
    user_profile = Profiles.objects.get(id=id)
    return render(request, 'mycvapp/modern-resume.html', {'user_profile': user_profile})

def dashboard(request):
    allprofiles = Profiles.objects.all()
    return render(request, 'mycvapp/modern-dashboard.html', {'allprofiles': allprofiles})

def save_profile(request):
    if request.method == 'POST':
        user_name = request.POST.get('user_name')
        user_email = request.POST.get('user_email')
        user_phone = request.POST.get('user_phone')
        user_degree = request.POST.get('user_degree')
        user_school = request.POST.get('user_school')
        user_university = request.POST.get('user_university')
        user_summary = request.POST.get('user_summary')
        user_previous_work = request.POST.get('user_previous_work')
        user_skills = request.POST.get('user_skills')

        profile = Profiles(
            user_name=user_name,
            user_email=user_email,
            user_phone=user_phone,
            user_degree=user_degree,
            user_school=user_school,
            user_university=user_university,
            user_summary=user_summary,
            user_previous_work=user_previous_work,
            user_skills=user_skills
        )
        profile.save()
        return redirect('dashboard')
    return render(request, 'mycvapp/modern_create_profile.html')

def download_resume(request, id):
    user_profile = Profiles.objects.get(id=id)
    template_path = 'mycvapp/download_resume.html'
    context = {'user_profile': user_profile}
    html = get_template(template_path).render(context)
    response = HttpResponse(content_type='application/pdf')
    response['Content-Disposition'] = f'attachment; filename="{user_profile.user_name}_resume.pdf"'
    pisa_status = pisa.CreatePDF(html, dest=response, encoding='utf-8')
    if pisa_status.err:
        return HttpResponse('We had some errors <pre>' + html + '</pre>')
    return response

def delete_profile(request,id):
    user_profile = Profiles.objects.get(id=id)
    if request.method == 'POST':
        user_profile.delete()
        return redirect('dashboard')
    
def update_item(request,id):
    from django.shortcuts import render, get_object_or_404, redirect

def edit_profile(request, id):
    profile = Profiles.objects.get(id=id)
    if request.method == 'POST':
        profile.user_name = request.POST.get('user_name')
        profile.user_email = request.POST.get('user_email')
        profile.user_phone = request.POST.get('user_phone')
        profile.user_degree = request.POST.get('user_degree')
        profile.user_school = request.POST.get('user_school')
        profile.user_university = request.POST.get('user_university')
        profile.user_summary = request.POST.get('user_summary')
        profile.user_previous_work = request.POST.get('user_previous_work')
        profile.user_skills = request.POST.get('user_skills')
        profile.save()
        return redirect('dashboard')
    return render(request, 'mycvapp/modern_create_profile.html', {'user_profile': profile})
    