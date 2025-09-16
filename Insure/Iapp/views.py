from django.shortcuts import render,redirect,get_object_or_404
from django.contrib.auth import authenticate
from django.contrib.auth.models import auth
from .models import*
from django.contrib import messages
import random
import re
from django.core.mail import send_mail
from django.conf import settings
from django.contrib.auth.models import User
from django.http import JsonResponse


# Create your views here.

def loginpg(request):
    return render(request,'login.html')

def loginfun(request):
    if request.method=='POST':
        usname=request.POST['uname']
        passw=request.POST['pass']
        user=authenticate(username=usname,password=passw)
        if user is not None:
            if user.is_staff == 1:
                auth.login(request,user)
                return redirect('adminhome')
            elif user.is_staff == 0:
                auth.login(request,user)
                return redirect('doctorhome')

        else:
            messages.info(request,"Invalid username or password...")
            return redirect('loginpg')



def adminhome(requset):
    return render(requset,'adminhome.html')


def addagent(request):
    if request.method == 'POST':
        fname = request.POST['fname']
        lname = request.POST['lname']
        uname = request.POST['username']
        email = request.POST['email']
        age = request.POST['age']
        phone = request.POST['phnumber']
        image = request.FILES.get('image')
        random_password = str(random.randint(100000, 999999))

        
        if not re.match(r"[^@]+@[^@]+\.com$", email):
            messages.error(request, "Enter a valid .com Email address")
            return redirect('addagent')

        
        if not phone.isdigit() or len(phone) != 10:
            messages.error(request, "Enter a valid 10-digit mobile number")
            return redirect('addagent')

        if Agent.objects.filter(phone_number=phone).exists():
            messages.error(request, "Phone number already exists.")
            return redirect('addagent')

        if User.objects.filter(username=uname).exists():
            messages.error(request, "Username already exists.")
            return redirect('addagent')

        if User.objects.filter(email=email).exists():
            messages.error(request, "Email already exists.")
            return redirect('addagent')

        
        user = User.objects.create_user(
            first_name=fname,
            last_name=lname,
            username=uname,
            email=email,
            password=random_password
        )

        
        Agent.objects.create(
            user=user,
            age=age,
            phone_number=phone,
            image=image
        )

        
        subject = 'Agent Account Created'
        message = f"""
        Hello {fname},

        Your agent account has been successfully created.

        Username: {uname}
        Password: {random_password}
        Email: {email}


        Regards,
        Admin Team
        """
        send_mail(subject, message, settings.EMAIL_HOST_USER, [email])

        messages.success(request, "Agent added successfully and login credentials sent to email.")
        return redirect('viewagent') 

    return render(request, 'addagent.html')


def checkusername(request):
    username = request.GET.get('username', '')
    exists = User.objects.filter(username=username).exists()
    return JsonResponse({'exists': exists})

def checkemail(request):
    email = request.GET.get('email', '')
    exists = User.objects.filter(email=email).exists()
    return JsonResponse({'exists': exists})

def checkphone(request):
    phone = request.GET.get('phone', '')
    exists = Agent.objects.filter(phone_number=phone).exists()
    return JsonResponse({'exists': exists})


def viewagent(request):
    agents = Agent.objects.all()
    return render(request, 'viewagent.html', {'agents': agents})

def editagent(request, agent_id):
    agent = get_object_or_404(Agent, id=agent_id)

    if request.method == 'POST':
        fname = request.POST['fname']
        lname = request.POST['lname']
        username = request.POST['username']
        email = request.POST['email']
        age = request.POST['age']
        phone = request.POST['phnumber']
        image = request.FILES.get('image')

        if not re.match(r"[^@]+@[^@]+\.com$", email):
            messages.error(request, "Enter a valid .com Email address")
            return redirect('editagent')
  
        if not phone.isdigit() or len(phone) != 10:
            messages.error(request, "Enter a valid 10-digit mobile number")
            return redirect('editagent')
        
        if Agent.objects.exclude(user_id=agent.user.id).filter(phone_number=phone).exists():
            messages.error(request, "Phone number already exists.")
            return redirect('editagent', agent_id=agent.id)

        if User.objects.exclude(id=agent.user.id).filter(username=username).exists():
            messages.error(request, "Username already taken.")
            return redirect('editagent', agent_id=agent.id)

        if User.objects.exclude(id=agent.user.id).filter(email=email).exists():
            messages.error(request, "Email already exists.")
            return redirect('editagent', agent_id=agent.id)

        user = agent.user
        user.first_name = fname
        user.last_name = lname
        user.username = username
        user.email = email
        user.save()

        
        agent.age = age
        agent.phone_number = phone
        if image:
            agent.image = image
        agent.save()

        messages.success(request, "Agent updated successfully.")
        return redirect('viewagent')

    return render(request, 'editagent.html', {'agent': agent})

def editcheckemail(request):
    email = request.GET.get('email', None)
    agent_id = request.GET.get('agent_id', None)

    exists = User.objects.filter(email=email)
    if agent_id:
        exists = exists.exclude(agent__id=agent_id)

    return JsonResponse({'exists': exists.exists()})


def editcheckusername(request):
    username = request.GET.get('username', None)
    agent_id = request.GET.get('agent_id', None)

    exists = User.objects.filter(username=username)
    if agent_id:
        exists = exists.exclude(agent__id=agent_id)

    return JsonResponse({'exists': exists.exists()})


def editcheckphone(request):
    phone = request.GET.get('phone', None)
    agent_id = request.GET.get('agent_id', None)

    exists = Agent.objects.filter(phone_number=phone)
    if agent_id:
        exists = exists.exclude(id=agent_id)

    return JsonResponse({'exists': exists.exists()})

def deleteagent(request, agent_id):
    agent = get_object_or_404(Agent, id=agent_id)
    user = agent.user
    user.delete()  
    messages.success(request, 'Agent deleted successfully.')
    return redirect('viewagent')

def addcampaign(request):
    agents = Agent.objects.all()

    if request.method == 'POST':
        name = request.POST.get('name')
        period = request.POST.get('period')
        startdate = request.POST.get('startdate')
        agent_id = request.POST.get('agent')
        latitude = request.POST.get('latitude')
        longitude = request.POST.get('longitude')

        try:
            agent = Agent.objects.get(id=agent_id)

            campaign = Campaign.objects.create(
                name=name,
                period=period,
                startdate=startdate,
                agent=agent,
                latitude=latitude if latitude else None,
                longitude=longitude if longitude else None
            )

            messages.success(request, 'Campaign added successfully.')
            return redirect('addcampaign')  

        except Agent.DoesNotExist:
            messages.error(request, 'Selected agent does not exist.')
        except Exception as e:
            messages.error(request, f'Error creating campaign: {str(e)}')

    return render(request, 'addcampaign.html', {'agents': agents})

def addcampaign(request):
    agents = Agent.objects.all()

    if request.method == 'POST':
        name = request.POST.get('name')
        period = request.POST.get('period')
        startdate = request.POST.get('startdate')
        agent_id = request.POST.get('agent')
        location = request.POST.get('location')

        try:
            agent = Agent.objects.get(id=agent_id)

            Campaign.objects.create(
                name=name,
                period=int(period),
                startdate=startdate,
                agent=agent,
                location=location,
            )

            messages.success(request, 'Campaign added successfully.')
            return redirect('addcampaign')

        except Agent.DoesNotExist:
            messages.error(request, 'Selected agent does not exist.')
        except ValueError:
            messages.error(request, 'Invalid input.')
        except Exception as e:
            messages.error(request, f'Error creating campaign: {str(e)}')

    return render(request, 'addcampaign.html', {'agents': agents})

def viewcampaign(request):
    campaigns = Campaign.objects.all()
    return render(request, 'viewcampaign.html', {'campaigns': campaigns})

def editcampaign(request, pk):
    campaign = get_object_or_404(Campaign, pk=pk)
    agents = Agent.objects.all()

    if request.method == 'POST':
        name = request.POST.get('name')
        period = request.POST.get('period')
        startdate = request.POST.get('startdate')
        agent_id = request.POST.get('agent')
        location = request.POST.get('location')

        try:
            agent = Agent.objects.get(id=agent_id)
            campaign.name = name
            campaign.period = period
            campaign.startdate = startdate
            campaign.agent = agent
            campaign.location = location
            campaign.save()

            messages.success(request, 'Campaign updated successfully.')
            return redirect('viewcampaign')
        except Exception as e:
            messages.error(request, f'Error updating campaign: {str(e)}')

    return render(request, 'editcampaign.html', {'campaign': campaign, 'agents': agents})

def deletecampaign(request, pk):
    campaign = get_object_or_404(Campaign, pk=pk)
    campaign.delete()
    messages.success(request, 'Campaign deleted successfully.')
    return redirect('viewcampaign')


def logoutuser(request):
    auth.logout(request)
    return redirect('loginpg')