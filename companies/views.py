from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login, logout
from django.contrib import messages
from .models import Company, Inquiry


def company_list(request):
    query = request.GET.get('q')
    category = request.GET.get('category')

    companies = Company.objects.all()

    if query:
        companies = companies.filter(name__icontains=query)

    if category:
        companies = companies.filter(category=category)

    return render(
        request,
        'companies/company_list.html',
        {'companies': companies}
    )


def company_detail(request, company_id):
    company = Company.objects.get(id=company_id)

    if request.method == 'POST':
        Inquiry.objects.create(
            company=company,
            name=request.POST.get('name'),
            email=request.POST.get('email'),
            message=request.POST.get('message')
        )

        messages.success(request, 'Your inquiry has been submitted.')

    return render(
        request,
        'companies/company_detail.html',
        {'company': company}
    )


def contact(request):
    return render(
        request,
        'companies/contact.html'
    )


def register(request):

    if request.method == 'POST':

        name = request.POST.get('name')
        email = request.POST.get('email')
        password = request.POST.get('password')

        if User.objects.filter(email=email).exists():

            return render(
                request,
                'companies/register.html',
                {'error': 'Email already exists'}
            )

        User.objects.create_user(
            username=email,
            email=email,
            password=password,
            first_name=name
        )

        messages.success(
            request,
            'Registration successful! Please login.'
        )

        return redirect('/login/')

    return render(
        request,
        'companies/register.html'
    )


def login_page(request):

    if request.method == 'POST':

        email = request.POST.get('email')
        password = request.POST.get('password')

        user = authenticate(
            username=email,
            password=password
        )

        if user:
            login(request, user)
            return redirect('/')

        return render(
            request,
            'companies/login.html',
            {'error': 'Invalid Email or Password'}
        )

    return render(
        request,
        'companies/login.html'
    )


def logout_page(request):
    logout(request)
    return redirect('/')