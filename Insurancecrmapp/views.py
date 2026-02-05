from django.shortcuts import render,redirect,get_object_or_404
from django.contrib.auth import authenticate
from django.contrib import messages,auth
from django.contrib.auth import login
from Insurancecrmapp.models import Agent
from Insurancecrmapp.models import CustomUser
from Insurancecrmapp.models import Client
from Insurancecrmapp.models import Campaign
from django.contrib import messages,auth
import secrets,os,re
import string
from django.core.mail import send_mail
from django.conf import settings

# Create your views here.
def home(request):
    return render(request,'home.html')

def login1(request):
    return render(request,'login1.html')

def contactus(request):
    return render(request,'contactus.html')


def login3(request):
    if request.method == 'POST':
        username=request.POST['username']
        password=request.POST['password']        
        user=authenticate(username=username,password=password)
        
        if user is not None:
          if user.user_type== '1':
               login(request,user)
               
               return redirect('admindashboard')
         
          elif user.user_type== '2':
               auth.login(request,user)
             
               return redirect('agentdashboard')
       
        
        else:
            messages.info(request,"Invalid Username/ Password")
            return redirect('login1')
    
    return render(request,'login1.html')

def admindashbaord(request):
    return render(request,'admindashboard.html')



def add_agent(request):
    return render(request,'add_agent.html')


def add_agentdb(request):
   
    if request.method == 'POST':
        firstname = request.POST['firstname']
        lastname = request.POST['lastname']
        username = request.POST['username']
        age = request.POST['age']
        address = request.POST['address']
        email = request.POST['email']
        user_type = request.POST['text']
        mobile_number = request.POST['number']
        image = request.FILES.get('a_file')

        if CustomUser.objects.filter(username=username).exists():
            messages.error(request, 'Username already exists')
            return redirect('add_agent')
        if CustomUser.objects.filter(email=email).exists():
            messages.error(request, 'Email already exists')
            return redirect('add_agent')

        # Generate a secure 8-character password
        alphabet = string.ascii_letters + string.digits
        password = ''.join(secrets.choice(alphabet) for _ in range(8))

        user = CustomUser.objects.create_user(
            username=username,
            first_name=firstname,
            last_name=lastname,
            email=email,
            user_type=user_type
        )
        user.set_password(password)
        user.save()

        agent = Agent(
            user=user,
            Age=age,
            Mobile_number=mobile_number,
            Image=image,
            Address=address
        )
        agent.save()
        
        send_mail(
            'Admin-Agent',
            f'Username: {user.username}\nPassword: {password}\nEmail: {user.email}',
            settings.EMAIL_HOST_USER,
            [user.email]
        )

        messages.success(request, 'Agent Added Successfully...')
        return redirect('add_agentdb')

    return render(request, 'add_agent.html')


def view_agent(request):
    if not request.user.is_authenticated:
         return redirect('login')

    agents = Agent.objects.all()  # Queryset of all agents
    return render(request, 'view_agent.html', {
         'agents': agents,  # Use 'agents' to match the template loop
     })


def agent_moredetail(request, id):
    if not request.user.is_authenticated:
        return redirect('login')  # Replace 'login' with your actual login URL name

    agent = get_object_or_404(Agent, id=id)
    return render(request, 'agent_moredetail.html', {'agent': agent})


def back(request):
    return redirect('view_agent')



def agent_collectedclient(request, agent_id):
    agent = get_object_or_404(Agent, id=agent_id)
    
    # Filter only the client marked as recently added
    clients = Client.objects.filter(agent=agent)

    return render(request, 'agent_collectedclient.html', {'agent': agent, 'clients': clients})


# def agent_collectedclient(request, agent_id):
#         agent = get_object_or_404(Agent, id=agent_id)
       
#         clients = Client.objects.filter(agent=agent)
#         return render(request, 'agent_collectedclient.html', {'agent': agent, 'clients': clients})


def agent_clientdetail(request, client_id):
    client = get_object_or_404(Client, id=client_id)
    return render(request, 'agent_clientdetail.html', {'client': client})


def back_agentclient(request):
    return redirect('view_agent')



def edit_agent(request, id):
    agent = get_object_or_404(Agent, id=id)
    if request.method == 'POST':
        # Update user fields
        agent.user.first_name = request.POST.get('firstname')
        agent.user.last_name = request.POST.get('lastname')
        agent.user.username = request.POST.get('username')
        agent.user.email = request.POST.get('email')
        agent.user.save()

        # Update agent fields
        agent.Age = request.POST.get('age')
        agent.Address = request.POST.get('address')
        agent.Mobile_number = request.POST.get('number')

        # Handle image upload
        if 'a_file' in request.FILES:
            # Delete old image if it exists
            if agent.Image and os.path.isfile(agent.Image.path):
                os.remove(agent.Image.path)
            # Save new image
            agent.Image = request.FILES['a_file']

        agent.save()
        messages.success(request, 'Agent Updated Successfully.')
        # return redirect('edit_agent')  # Replace with your actual redirect URL name

    return render(request, 'agent_edit.html', {'agent': agent})


def delete_agent(request, id):
    agent = get_object_or_404(Agent, id=id)
    user = agent.user
    agent.delete()
    user.delete()
    return redirect('view_agent')



def agentdashboard(request):
    return render(request,'agentdashboard.html')


def add_client(request):
   return render(request,'add_client.html')






def add_clientdb(request):

    agent = Agent.objects.get(user=request.user)
    Client.objects.filter(agent=agent).update(is_added=False)
   
    if request.method == 'POST':
        name = request.POST.get('name')
        number = request.POST.get('number')
        address = request.POST.get('address')
        age = request.POST.get('age')
        date_of_birth = request.POST.get('date_of_birth')
        profession = request.POST.get('profession')
        qualification = request.POST.get('qualification')
        annual_income = request.POST.get('annual_income')
        aadhaar_number = request.POST.get('aadhar_card_number')
        pan_card_number = request.POST.get('pan_card_number')
        income_level = request.POST.get('income_level')
        presence_of_kids = request.POST.get('presence_of_kids') == 'on'
        source_of_information = request.POST.get('source_of_information')
        customer_service_satisfaction = request.POST.get('customer_service_satisfaction')
        claim_satisfaction = request.POST.get('claim_satisfaction')
        insurance_markup_area = request.POST.get('insurance_markup_area')
        agent_visited_policy = request.POST.get('agent_visited_policy') == 'on'
        willingness_to_purchase_insurance = request.POST.get('willingness_to_purchase_insurance') == 'on'
        willingness_to_share_previous_insurance = request.POST.get('willingness_to_share_previous_insurance') == 'on'
        customer_preferences = request.POST.get('customer_preferences')
        agent_notes = request.POST.get('agent_notes')
        willingness_to_switch_insurance = request.POST.get('willingness_to_switch_insurance') == 'on'
        existing_profile_details = request.POST.get('existing_profile_details')
        company_name = request.POST.get('company_name')
        insurance = request.POST.get('insurance')
        claim_status = request.POST.get('claim_status')
        


        aadhaar_number = request.POST.get('aadhar_card_number', '').replace(' ', '')
        pan_number = request.POST.get('pan_number', '').upper()

        
        pan_regex = re.compile(r'^[A-Z]{5}[0-9]{4}[A-Z]{1}$')

       

        errors = []

        aadhaar_regex = re.compile(r'^[2-9]{1}[0-9]{3}[0-9]{4}[0-9]{4}$')
        if not aadhaar_regex.match(aadhaar_number):
            errors.append("Invalid Aadhaar number. It must be exactly 12 digits and cannot start with 0 or 1.")

       
        

       
        if pan_number and not pan_regex.match(pan_number):
            errors.append("Invalid PAN number.")

        if errors:
            return render(request, 'add_client.html', {'errors': errors})

        # Create and save the Client object
        client = Client(
            name=name,
            number=number,
            address=address,
            age=age,
            date_of_birth=date_of_birth,
            profession=profession,
            qualification=qualification,
            annual_income=annual_income,
            aadhar_card_number=aadhaar_number,
            pan_card_number=pan_card_number,
            income_level=income_level,
            presence_of_kids=presence_of_kids,
            source_of_information=source_of_information,
            customer_service_satisfaction=customer_service_satisfaction,
            claim_satisfaction=claim_satisfaction,
            insurance_markup_area=insurance_markup_area,
            agent_visited_policy=agent_visited_policy,
            willingness_to_purchase_insurance=willingness_to_purchase_insurance,
            willingness_to_share_previous_insurance=willingness_to_share_previous_insurance,
            customer_preferences=customer_preferences,
            agent_notes=agent_notes,
            willingness_to_switch_insurance=willingness_to_switch_insurance,
            existing_profile_details=existing_profile_details,
            company_name=company_name,
            insurance=insurance,
            claim_status=claim_status,
            user=request.user,
            agent=agent,
            is_added=True,
        )
        client.save()
        messages.success(request, 'New Client Added successfully.')
        return redirect('add_client')  # Replace with your desired redirect URL

    return render(request, 'add_client.html')


def view_client(request):
    if not request.user.is_authenticated:
        return redirect('login')  # optional: require login

    # clients=Client.objects.all()
    clients = Client.objects.filter(user=request.user)
    return render(request, 'view_client.html', {'clients': clients})


def client_moredetails(request, client_id):
    client = get_object_or_404(Client, id=client_id)
    return render(request, 'client_moredetails.html', {'client': client})


def client_back(request):
    return redirect('view_client')



from datetime import date

def edit_client(request, client_id):
    client = get_object_or_404(Client, id=client_id)

    if request.method == 'POST':
        errors = []

        # Cleaned fields
        name = request.POST.get('name', '').strip()
        number = request.POST.get('number', '').strip()
        address = request.POST.get('address', '').strip()
        age = request.POST.get('age', '').strip()
        date_of_birth = request.POST.get('date_of_birth', '').strip()
        profession = request.POST.get('profession', '').capitalize()
        qualification = request.POST.get('qualification', '').title()
        annual_income = request.POST.get('annual_income', '').strip()

        aadhar_raw = request.POST.get('aadhar_card_number', '').replace(' ', '')
        pan_raw = request.POST.get('pan_card_number', '').replace(' ', '').upper()

        # Validate Aadhaar
        if not re.match(r'^[2-9]{1}[0-9]{11}$', aadhar_raw):
            errors.append("Invalid Aadhaar number. Must be 12 digits and start with 2–9.")

        # Validate PAN
        if not re.match(r'^[A-Z]{5}[0-9]{4}[A-Z]$', pan_raw):
            errors.append("Invalid PAN format. Should be 5 letters, 4 digits, 1 letter (e.g. ABCDE1234F).")

        # Validate DOB
        try:
            dob = date.fromisoformat(date_of_birth)
            if dob.year < 1900 or dob > date.today():
                errors.append("Invalid Date of Birth.")
        except ValueError:
            errors.append("Invalid date format.")

        if errors:
            for error in errors:
                messages.error(request, error)
            return render(request, 'edit_client.html', {'client': client})

        # Save fields if valid
        client.name = name
        client.number = number
        client.address = address
        client.age = age
        client.date_of_birth = date_of_birth
        client.profession = profession
        client.qualification = qualification
        client.annual_income = annual_income
        client.aadhar_card_number = aadhar_raw
        client.pan_card_number = pan_raw
        client.income_level = request.POST.get('income_level', '')
        client.presence_of_kids = request.POST.get('presence_of_kids') == 'on'
        client.source_of_information = request.POST.get('source_of_information', '')
        client.customer_service_satisfaction = request.POST.get('customer_service_satisfication')
        client.insurance_markup_area = request.POST.get('insurance_markup_area', '')
        client.customer_preferences = request.POST.get('customer_preferences', '')
        client.agent_notes = request.POST.get('agent_notes', '')
        client.company_name = request.POST.get('company_name', '')
        client.insurance = request.POST.get('insurance', '')
        client.claim_status = request.POST.get('claim_status', '')
        client.agent_visited_policy = request.POST.get('agent_visited_policy') == 'on'
        client.willingness_to_purchase_insurance = request.POST.get('willingness_to_purchase_insurance') == 'on'
        client.willingness_to_share_previous_insurance = request.POST.get('willingness_to_share_previous_insurance') == 'on'
        client.willingness_to_switch_insurance = request.POST.get('willingness_to_switch_insurance') == 'on'

        client.save()
        messages.success(request, 'Client updated successfully.')

      
    return render(request, 'edit_client.html', {'client': client})


def delete_client(request, client_id):
      client = get_object_or_404(Client, id=client_id)
      client.delete()
      return redirect('view_client')



def logout(request):
    return render(request,'login1.html')




def add_campaign(request):
   
    agents = Agent.objects.select_related('user').all()  # fetch Agent instances with user attached
  
    return render(request, 'add_campaign.html', {'agents': agents})




def add_campaigndb(request):
    agents = Agent.objects.select_related('user').all()
    Campaign.objects.update(is_added=False)

    if request.method == 'POST':
        user_id = request.POST.get('user')
        location = request.POST.get('location')
        date = request.POST.get('date')
        time = request.POST.get('time')
        image = request.FILES.get('c_file')
        name = request.POST.get('name')
        description = request.POST.get('description')
        selected_agent_ids = request.POST.getlist('agents')  # ✅ multiple agent IDs

        user = CustomUser.objects.filter(id=user_id).first()

        campaign = Campaign.objects.create(
            user=user,
            location=location,
            date=date,
            time=time,
            image=image,
            name=name,
            description=description,
            is_added=True,
        )

        if selected_agent_ids:
            agents_selected = Agent.objects.filter(id__in=selected_agent_ids)
            campaign.agents.set(agents_selected)

        messages.success(request, 'Campaign Added Successfully.')
        return redirect('add_campaign')

    return render(request, 'add_campaign.html', {'agents': agents})


def view_campaign(request):
    campaigns = Campaign.objects.all().order_by('-date')  # Optional: latest first
    # clients = Client.objects.filter(user=request.user, is_added=True)
    return render(request, 'view_campaign.html', {'campaigns': campaigns})




def agent_participate(request, campaign_id):
    campaign = get_object_or_404(Campaign, id=campaign_id)
    agents = campaign.agents.all()
    return render(request, 'agent_participate.html', {
        'campaign': campaign,
        'agents': agents,
    })



def agent_back(request):
    return redirect('view_campaign')



# def campaign_collectedclients(request, campaign_id):
#     campaign = get_object_or_404(Campaign, id=campaign_id)
    
#     # Filter only the client marked as recently added
    
#     clients = Client.objects.filter(campaign=campaign, is_added=True)
#     return render(request, 'campaign_collectedclients.html', {
#         'client': clients,
#         'campaign': campaign,
#     })
def campaign_collectedclients(request, campaign_id):
    campaign = get_object_or_404(Campaign, id=campaign_id)
    client = Client.objects.filter(campaign=campaign).first()
    return render(request, 'campaign_collectedclients.html', {
        'client': client,
        'campaign': campaign,
    })
    # if client:
    #     client.is_added = False
    #     client.save()
    # return response



def view_campaigncollectedclients(request, client_id):
    client = get_object_or_404(Client, id=client_id)
    return render(request, 'view_campaigncollectedclients.html', {'client': client})


def back_campaign(request):
    return redirect('view_campaign')



def edit_campaign(request, campaign_id):
    campaign = get_object_or_404(Campaign, id=campaign_id)
    agents = Agent.objects.all()

    if request.method == 'POST':
        campaign.name = request.POST.get('name')
        campaign.description = request.POST.get('description')
        campaign.location = request.POST.get('location')
        campaign.date = request.POST.get('date')
        campaign.time = request.POST.get('time')

        if 'c_file' in request.FILES:
            campaign.image = request.FILES['c_file']

        campaign.save()

        selected_agent_ids = request.POST.getlist('agents')
        campaign.agents.set(selected_agent_ids)

        return redirect('view_campaign')  # Replace with your actual redirect

    return render(request, 'edit_campaign.html', {
        'campaign': campaign,
        'agents': agents,
    })


def delete_campaign(request, campaign_id):
    campaign = get_object_or_404(Campaign, id=campaign_id)
    campaign.delete()
    return redirect('view_campaign')  # Make sure this name matches your URL pattern



def reset_password(request):
    return render(request,'reset_password.html')

from django.contrib.auth import update_session_auth_hash
from django.contrib.auth.decorators import login_required


@login_required
def reset(request):
    if request.method == 'POST':
        current_password = request.POST.get('current_password', '').strip()
        new_password = request.POST.get('new_password', '').strip()
        confirm_password = request.POST.get('confirm_password', '').strip()

        user = request.user

        # Check if current password is correct
        if not user.check_password(current_password):
            messages.error(request, 'Current password is incorrect.')
            return redirect('reset_password')

        # Check if new password is different from current password
        if current_password == new_password:
            messages.error(request, 'New password must be different from the current password.')
            return redirect('reset_password')

        # Check if new password matches confirmation
        if new_password != confirm_password:
            messages.error(request, 'New password and confirmation do not match.')
            return redirect('reset_password')

        # Validate password complexity
        if (
            len(new_password) < 6 or
            not any(char.isupper() for char in new_password) or
            not any(char.isdigit() for char in new_password) or
            not any(char in '!@#$%^&*()_+-=[]{}|;:,.<>?/~' for char in new_password)
        ):
            messages.error(
                request,
                'Password must be at least 6 characters long and contain at least one uppercase letter, one digit, and one special character.'
            )
            return redirect('reset_password')

        # Set the new password
        user.set_password(new_password)
        user.save()
        update_session_auth_hash(request, user)  # Keeps the user logged in after password change
        messages.success(request, 'Password changed successfully.')
        return redirect('login3')

    return render(request, 'reset_password.html')


def edit_profile(request):
    agent = Agent.objects.get(user=request.user)
    
    return render(request,'edit_profile.html',{'agent':agent})

def editprofile_agent(request, id):
    agent = get_object_or_404(Agent, user_id=id)
    user = get_object_or_404(CustomUser, id=id)

    if request.method == 'POST':
        user.first_name = request.POST.get('firstname', '').strip()
        user.last_name = request.POST.get('lastname', '').strip()
        user.username = request.POST.get('username', '').strip()
        user.email = request.POST.get('email', '').strip()

        agent.Age = request.POST.get('age', '').strip()
        agent.Address = request.POST.get('address', '').strip()
        agent.Mobile_number = request.POST.get('number', '').strip()

        # Handle image update
        if 'a_file' in request.FILES:
            new_image = request.FILES['a_file']
            if agent.Image and os.path.isfile(agent.Image.path):
                os.remove(agent.Image.path)
            agent.Image = new_image

        user.save()
        agent.save()

        messages.success(request, 'Profile updated successfully.')
        return redirect('view_profile')

    return render(request, 'edit_profile.html', {'agent': agent})


def view_profile(request):
    user =request.user
    agent=Agent.objects.get(user=user)
    
   
    return render(request,'view_profile.html',{'agent':agent})



def back1(request):
    return redirect('agentdashboard')


def alloted_campaign(request):
    # Retrieve the Agent instance associated with the logged-in user
    agent = get_object_or_404(Agent, user=request.user)
    
    # Filter campaigns assigned to this agent
    campaigns = Campaign.objects.filter(agents=agent).order_by('-date')
    
    return render(request, 'alloted_campaign.html', {'campaigns': campaigns})


# def alloted_campaign(request):
#     user = request.user
#     campaigns = Campaign.objects.filter(agents=user).order_by('-date')
#     return render(request, 'alloted_campaign.html', {'campaigns': campaigns})
# def alloted_campaign(request):
#     latest_campaign = Campaign.objects.order_by('-date').first()
#     return render(request, 'alloted_campaign.html', {'campaigns': [latest_campaign] if latest_campaign else []})



def add_clientlist(request, campaign_id):
    campaign = get_object_or_404(Campaign, id=campaign_id)
       
    
    return render(request, 'add_clientlist.html', {'campaign': campaign})



import re

def add_clientlistdb(request):
    if request.method == 'POST':
        # Get logged-in user's agent instance
        try:
            agent = Agent.objects.get(user=request.user)
        except Agent.DoesNotExist:
            messages.error(request, "No agent profile found for the current user.")
            return redirect('some_error_or_dashboard_page')

        # Get campaign from hidden input campaign_id
        campaign_id = request.POST.get('campaign_id')
        campaign = get_object_or_404(Campaign, id=campaign_id)

        # Create new client object with form data
        client = Client()

        # Assign ForeignKeys
        client.agent = agent
        client.campaign = campaign
        client.user = request.user

        # Map form fields to client model fields
        client.name = request.POST.get('name')
        client.number = request.POST.get('number')
        client.address = request.POST.get('address')
        client.age = request.POST.get('age')
        client.date_of_birth = request.POST.get('date_of_birth')
        client.profession = request.POST.get('profession')
        client.qualification = request.POST.get('qualification')
        client.annual_income = request.POST.get('annual_income')
        client.aadhar_card_number = request.POST.get('aadhar_card_number')
        client.pan_card_number = request.POST.get('pan_card_number')
        client.income_level = request.POST.get('income_level')
        client.presence_of_kids = 'presence_of_kids' in request.POST
        client.source_of_information = request.POST.get('source_of_information')
        client.customer_service_satisfaction = request.POST.get('customer_service_satisfaction')
        client.claim_satisfaction = request.POST.get('claim_satisfaction')
        client.insurance_markup_area = request.POST.get('insurance_markup_area')
        client.agent_visited_policy = 'agent_visited_policy' in request.POST
        client.willingness_to_purchase_insurance = 'willingness_to_purchase_insurance' in request.POST
        client.willingness_to_share_previous_insurance = 'willingness_to_share_previous_insurance' in request.POST
        client.customer_preferences = request.POST.get('customer_preferences')
        client.agent_notes = request.POST.get('agent_notes')
        client.willingness_to_switch_insurance = 'willingness_to_switch_insurance' in request.POST
        client.existing_profile_details = request.POST.get('existing_profile_details')
        client.company_name = request.POST.get('company_name')
        client.insurance = request.POST.get('insurance')
        client.claim_status = request.POST.get('claim_status')
        client.is_added = True

        # Validate Aadhaar number

        raw_aadhaar = request.POST.get('aadhar_card_number', '')
        cleaned_aadhaar = raw_aadhaar.replace(" ", "").strip()

        aadhaar_regex = re.compile(r'^[2-9][0-9]{11}$')
        errors = []

        if not aadhaar_regex.match(cleaned_aadhaar):
            errors.append("Invalid Aadhaar number. It must be a 12-digit number starting with 2-9.")

        # If valid, store the cleaned Aadhaar number (without spaces)
        client.aadhar_card_number = cleaned_aadhaar
        # Validate PAN number
        pan_number = client.pan_card_number.strip().upper()
        pan_regex = re.compile(r'^[A-Z]{5}[0-9]{4}[A-Z]{1}$')

        if pan_number and not pan_regex.match(pan_number):
            errors.append("Invalid PAN number.")

        if errors:
            return render(request, 'add_clientlistdb.html', {'errors': errors})

        # Save the client
        client.save()

        messages.success(request, "Client added successfully!")
        return redirect('add_clientlistdb')  # Redirect where you want after success

    # If GET request or others, maybe redirect or show form page
    return render(request, 'add_clientlist.html')




# from django.shortcuts import render, redirect, get_object_or_404
# from django.contrib import messages
# from .models import Agent, Campaign, Client  # Import your models

# def add_clientlistdb(request):
#     if request.method == 'POST':
#         # Get logged-in user's agent instance
#         try:
#             agent = Agent.objects.get(user=request.user)
#         except Agent.DoesNotExist:
#             messages.error(request, "No agent profile found for the current user.")
#             return redirect('some_error_or_dashboard_page')

#         # Get campaign from hidden input campaign_id
#         campaign_id = request.POST.get('campaign_id')
#         campaign = get_object_or_404(Campaign, id=campaign_id)


       

#         # Create new client object with form data
#         client = Client()

#         # Assign ForeignKeys
#         client.agent = agent
#         client.campaign = campaign
#         client.user = request.user

#         # Map form fields to client model fields
#         client.name = request.POST.get('name')
#         client.number = request.POST.get('number')
#         client.address = request.POST.get('address')
#         client.age = request.POST.get('age')
#         client.date_of_birth = request.POST.get('date_of_birth')
#         client.profession = request.POST.get('profession')
#         client.qualification = request.POST.get('qualification')
#         client.annual_income = request.POST.get('annual_income')
#         client.aadhar_card_number = request.POST.get('aadhar_card_number')
#         client.pan_card_number = request.POST.get('pan_card_number')
#         client.income_level = request.POST.get('income_level')
#         client.presence_of_kids = 'presence_of_kids' in request.POST
#         client.source_of_information = request.POST.get('source_of_information')
#         client.customer_service_satisfaction = request.POST.get('customer_service_satisfaction')
#         client.claim_satisfaction = request.POST.get('claim_satisfaction')
#         client.insurance_markup_area = request.POST.get('insurance_markup_area')
#         client.agent_visited_policy = 'agent_visited_policy' in request.POST
#         client.willingness_to_purchase_insurance = 'willingness_to_purchase_insurance' in request.POST
#         client.willingness_to_share_previous_insurance = 'willingness_to_share_previous_insurance' in request.POST
#         client.customer_preferences = request.POST.get('customer_preferences')
#         client.agent_notes = request.POST.get('agent_notes')
#         client.willingness_to_switch_insurance = 'willingness_to_switch_insurance' in request.POST
#         client.existing_profile_details = request.POST.get('existing_profile_details')
#         client.company_name = request.POST.get('company_name')
#         client.insurance = request.POST.get('insurance')
#         client.claim_status = request.POST.get('claim_status')
#         client.is_added=True

#         # Validate DOB
        
#         # Save the client
#         client.save()

#         messages.success(request, "Client added successfully!")
#         return redirect('add_clientlistdb')  # Redirect where you want after success

#     # If GET request or others, maybe redirect or show form page
#     return render(request,'add_clientlist.html')
















































