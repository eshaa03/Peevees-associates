from django.shortcuts import render, redirect, HttpResponse
from . import models
import smtplib
from django.core.mail import send_mail




# Create your views here.

def index(request):
    return render(request, 'index.html')


def constructor(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        email = request.POST.get('email')
        phone = request.POST.get('phone')
        password = request.POST.get('password')
        
        # Check if email exists in any model
        if models.Constructorlogin.objects.filter(email=email).exists():
            alert = "<script>alert('Email already exists in constructor accounts. Please try a different email.'); window.location.href='/constructor/'; </script>"
            return HttpResponse(alert)
        elif models.userreg.objects.filter(email=email).exists():
            alert = "<script>alert('Email already exists in user accounts. Please try a different email.'); window.location.href='/constructor/'; </script>"
            return HttpResponse(alert)
        elif models.Worker.objects.filter(email=email).exists():
            alert = "<script>alert('Email already exists in worker accounts. Please try a different email.'); window.location.href='/constructor/'; </script>"
            return HttpResponse(alert)
            
        if not email or not password:
            alert = "<script>alert('Please fill all the fields'); window.location.href='/constructor/'; </script>"
            return HttpResponse(alert)
            
        object = models.Constructorlogin(
            name=name,
            email=email,
            phone=phone,
            password=password
        )
        object.save()
        return redirect('indexpage')
    return render(request, 'constructor.html')





def adminpage(request):
    user_count = models.userreg.objects.count()
    worker_count = models.Worker.objects.count()
    project_count = models.NewProject.objects.count()
    return render(request, 'adminpage.html', {
        'user_count': user_count,
        'worker_count': worker_count,
        'project_count': project_count,
    })





def adminlogin(request):
    if request.method == 'POST':
        email = request.POST.get('email')
        password = request.POST.get('password')
        e = 'esha@gmail.com'
        P = '1234'
        if email == e and password == P:
            return redirect('adminpage')
        else:
            alert = "<script>alert('Invalid Email or Password'); window.location.href='/adminlogin/'; </script>"
            return HttpResponse(alert)
    else:
        return render(request, 'adminlogin.html')


def addproduct(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        image = request.FILES.get('image')
        location = request.POST.get('location')
        sector = request.POST.get('sector')
        description = request.POST.get('description')
        project_type = request.POST.get('project_type')
        try:
            object = models.product(name=name, image=image, description=description, project_type=project_type, location=location, sector=sector)
            object.save()
            return redirect('addproduct')
        except Exception as e:
            alert = "<script>alert('Error saving product: " + str(e) + "'); window.location.href='/addproduct/'; </script>"
            return HttpResponse(alert)
    return render(request, 'addproduct.html')


def con_completed(request):
    con = models.product.objects.filter(project_type='Completed')  # Changed get to filter to handle multiple objects
    return render(request, 'completed.html', {'con': con})


def con_ongoing(request):
    con = models.product.objects.filter(project_type='Ongoing')  # Changed get to filter to handle multiple objects
    return render(request, 'ongoing.html', {'con': con})


def user_reg(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        address = request.POST.get('address')
        email = request.POST.get('email')
        number = request.POST.get('number')
        password = request.POST.get('password')
        age = request.POST.get('age')
        image = request.FILES.get('image')
        
        # Check if email exists in any model
        if models.userreg.objects.filter(email=email).exists():
            alert = "<script>alert('Email already exists in user accounts. Please try a different email.'); window.location.href='/userreg/'; </script>"
            return HttpResponse(alert)
        elif models.Worker.objects.filter(email=email).exists():
            alert = "<script>alert('Email already exists in worker accounts. Please try a different email.'); window.location.href='/userreg/'; </script>"
            return HttpResponse(alert)
        elif models.Constructorlogin.objects.filter(email=email).exists():
            alert = "<script>alert('Email already exists in constructor accounts. Please try a different email.'); window.location.href='/userreg/'; </script>"
            return HttpResponse(alert)
        
        if not email or not password:
            alert = "<script>alert('Email and password are required'); window.location.href='/userreg/'; </script>"
            return HttpResponse(alert)
        
        object = models.userreg(
            name=name,
            address=address,
            email=email,
            number=number,
            password=password,
            age=age,
            image=image
        )
        object.save()
        return redirect('/userlogin/')
    return render(request, 'userreg.html')


def login(request):
    if request.method == 'POST':
        email = request.POST.get('email')
        password = request.POST.get('password')
        
        # Admin login check
        admin_email = 'esha@gmail.com'
        admin_password = '1234'
        if email == admin_email and password == admin_password:
            return redirect('adminpage')
        
        # User login check
        try:
            user = models.userreg.objects.get(email=email, password=password)
            request.session['email'] = email
            return redirect('/home/')
        except models.userreg.DoesNotExist:
            # Worker login check
            try:
                worker = models.Worker.objects.get(email=email, password=password)
                request.session['Wemail'] = email
                return redirect('/workerhome/')
            except models.Worker.DoesNotExist:
                # Constructor login check
                try:
                    constructor = models.Constructorlogin.objects.get(email=email, password=password)
                    request.session['Cemail'] = email
                    return redirect('/constructorhome/')  # You need to create this view and URL
                except models.Constructorlogin.DoesNotExist:
                    alert = "<script>alert('Invalid email or password'); window.location.href='/userlogin/'; </script>"
                    return HttpResponse(alert)
    else:
        return render(request, 'userlogin.html')


def logout(request):
    request.session.flush()
    return redirect('/')


def home(request):
    return render(request, 'home.html')


def register_worker(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        address = request.POST.get('address')
        email = request.POST.get('email')
        number = request.POST.get('number')
        password = request.POST.get('password')
        age = request.POST.get('age')
        image = request.FILES.get('image')

        # Check if email exists in any model
        if models.Worker.objects.filter(email=email).exists():
            alert = "<script>alert('Email already exists in worker accounts. Please try a different email.'); window.location.href='/worker/';</script>"
            return HttpResponse(alert)
        elif models.userreg.objects.filter(email=email).exists():
            alert = "<script>alert('Email already exists in user accounts. Please try a different email.'); window.location.href='/worker/';</script>"
            return HttpResponse(alert)
        elif models.Constructorlogin.objects.filter(email=email).exists():
            alert = "<script>alert('Email already exists in constructor accounts. Please try a different email.'); window.location.href='/worker/';</script>"
            return HttpResponse(alert)

        if not email or not password:
            alert = "<script>alert('Email and password are required'); window.location.href='/worker/';</script>"
            return HttpResponse(alert)

        worker = models.Worker(
            name=name,
            address=address,
            email=email,
            number=number,
            password=password,
            age=age,
            image=image
        )
        worker.save()
        
        try:
            send_mail(
                'Your account details',
                f"Hello {name}. Your email address is: {email} and your password is: {password}",
                from_email="revexa003@gmail.com",
                recipient_list=[email]
            )
        except Exception as e:
            print(f"Error sending email: {e}")
            # Continue even if email fails
            
        return redirect('adminpage')
    else:
        return render(request, 'worker.html')


def worker_login(request):
    if request.method == 'POST':
        email = request.POST.get('email')
        password = request.POST.get('password')
        try:
            worker = models.Worker.objects.get(email=email, password=password)
            request.session['Wemail'] = email
            return redirect('/workerhome/')
        except models.Worker.DoesNotExist:
            alert = "<script>alert('Invalid email or password'); window.location.href='/workerlogin/'; </script>"
            return HttpResponse(alert)
    else:
        return render(request, 'workerlogin.html')


def workerhome(request):
    """
    Add this view for the worker home page
    Ensure that you also add this to your urls.py
    """
    if 'Wemail' not in request.session:
        return redirect('workerlogin')
    return render(request, 'workerhome.html')




def userlist(request):
    user=models.userreg.objects.all()
    return render(request,'userlist.html',{'user':user})


def workerlist(request):
    user=models.Worker.objects.all()
    return render(request,'workerlist.html',{'user':user})

def add_project(request):
    if 'email' not in request.session:
        return redirect('login')
    
    if request.method == 'POST':
        try:
            # Get form data
            user = models.userreg.objects.get(email=request.session['email'])

            name = request.POST.get('name')
            image = request.FILES.get('image')  # For file uploads
            description = request.POST.get('description')
            location = request.POST.get('location')
            sector = request.POST.get('sector')
            project_type = request.POST.get('project_type')

            # Create and save project
            project = models.NewProject(
                user=user,
                name=name,
                image=image,
                description=description,
                location=location,
                sector=sector,
                project_type=project_type
            )
            project.save()
            
            alert = "<script>alert('Project added successfully!'); window.location.href='/user_projectlist/'; </script>"
            return HttpResponse(alert)
            
        except Exception as e:
            alert = "<script>alert('Error adding project'); window.location.href='/add_project/'; </script>"
            return HttpResponse(alert)
    
    # GET request - show empty form
    return render(request, 'add_project.html', {
        'sector_choices': [('Public','Public'),('Private','Private')],
        'project_type_choices': models.NewProject.PROJECT_TYPE_CHOICES
    })


def user_projectlist(request):
    if 'email' not in request.session:
        return redirect('login')

    user = models.userreg.objects.get(email=request.session['email'])
    projects = models.NewProject.objects.filter(user=user)

    return render(request, 'user_projectlist.html', {'projects': projects,'user':user})



def userdlt(request,id):
    user=models.userreg.objects.get(id=id)
    user.delete()
    return redirect('userlist')

def workerdlt(request,id):
    user=models.Worker.objects.get(id=id)
    user.delete()
    return redirect('workerlist')

def projectdlt(request,id):
    project=models.NewProject.objects.get(id=id)
    project.delete()
    return redirect('user_projectlist')

def projectdlt1(request,id):
    project=models.NewProject.objects.get(id=id)
    project.delete()
    return redirect('projectsonadmin')

from .models import NewProject, AssignedWorker

def projectsonadmin(request):
    projects = NewProject.objects.all()

    # Prepare project with assigned worker data
    project_data = []
    for project in projects:
        assigned_workers = AssignedWorker.objects.filter(project=project).select_related('worker')
        project_data.append({
            'project': project,
            'assigned_workers': assigned_workers
        })

    return render(request, 'projectsonadmin.html', {
        'project_data': project_data
    })



def assign_work(request):
    if request.method=='POST':
        worker_id=request.POST.get('worker_id')
        user_id=request.POST.get('user_id')
        status=request.POST.get('status')
        image=request.FILES.get('image')
        description=request.POST.get('description')
        worker=models.Worker.objects.get(id=worker_id)
        user=models.userreg.objects.get(id=user_id) 
        work=models.WorkerAssign(worker=worker,user=user,status=status,image=image,description=description)
        work.save()
        return redirect('assign_work')
    return render(request,'assign_work.html')


# views.py
from django.shortcuts import render, get_object_or_404, redirect
from django.contrib import messages
from .models import Worker, NewProject, AssignedWorker, Message

# ADMIN: Assign workers to a project
def assign_workers(request, project_id):
    project = get_object_or_404(NewProject, id=project_id)
    workers = Worker.objects.all()

    if request.method == 'POST':
        worker_id = request.POST.get('worker_id')
        message_content = request.POST.get('message')

        worker = get_object_or_404(Worker, id=worker_id)

        # Assign worker to project
        assigned, created = AssignedWorker.objects.get_or_create(
            project=project,
            worker=worker,
            defaults={'status': 'Not Taken'}
        )

        if not created:
            messages.warning(request, f"{worker.name} is already assigned to this project.")
        else:
            # Save the message
            Message.objects.create(worker=worker, project=project, content=message_content)
            messages.success(request, f"Assigned {worker.name} to project and message sent.")

        return redirect('assign_workers', project_id=project_id)

    return render(request, 'assign_workers.html', {'workers': workers, 'project': project})

from django.shortcuts import render, get_object_or_404, redirect
from django.contrib import messages
from .models import Worker, NewProject, Message, AssignedWorker

def send_message(request, worker_id, project_id):
    worker = get_object_or_404(Worker, id=worker_id)
    project = get_object_or_404(NewProject, id=project_id)

    if request.method == 'POST':
        message_content = request.POST.get('message')

        # Assign worker to project if not already assigned
        assigned, created = AssignedWorker.objects.get_or_create(
            project=project,
            worker=worker,
            defaults={'status': 'Not Taken'}
        )

        if not created:
            messages.warning(request, f"{worker.name} is already assigned to this project.")
        else:
            messages.success(request, f"{worker.name} assigned to project.")

        # Save the message
        Message.objects.create(worker=worker, project=project, content=message_content)
        messages.success(request, "Message sent successfully.")

        return redirect('assign_workers', project_id=project.id)

    return render(request, 'send_message.html', {'worker': worker, 'project': project})
from django.shortcuts import render, get_object_or_404
from .models import Message, AssignedWorker, Worker

from django.shortcuts import render, get_object_or_404, redirect
from .models import Message, AssignedWorker, Worker

def worker_messages(request):
    # Get worker from session email
    email = request.session.get('Wemail')
    if not email:
        return redirect('/workerlogin/')  # Redirect to login if session expired or not set

    worker = get_object_or_404(Worker, email=email)

    messages_list = Message.objects.filter(worker=worker).select_related('project').order_by('-sent_at')

    # Attach status to each message
    messages_with_status = []
    for msg in messages_list:
        try:
            assignment = AssignedWorker.objects.get(project=msg.project, worker=worker)
            status = assignment.status
        except AssignedWorker.DoesNotExist:
            status = "Not Assigned"
        messages_with_status.append({
            'message': msg,
            'status': status
        })

    return render(request, 'worker_messages.html', {
        'messages_with_status': messages_with_status,
        'worker': worker,
    })





# WORKER: Update project status
def update_status(request, project_id):
    email = request.session.get('Wemail')
    if not email:
        return redirect('workerlogin')
    
    worker = get_object_or_404(Worker, email=email)
    assignment = get_object_or_404(AssignedWorker, project_id=project_id, worker=worker)

    if request.method == 'POST':
        new_status = request.POST.get('status')
        assignment.status = new_status
        assignment.save()
        messages.success(request, "Project status updated successfully.")
        return redirect('worker_messages')

    return render(request, 'update_status1.html', {
        'assignment': assignment,
    })



from django.shortcuts import render, get_object_or_404
from .models import NewProject, AssignedWorker

def project_status_view(request, project_id):
    project = get_object_or_404(NewProject, id=project_id)
    assigned_workers = AssignedWorker.objects.filter(project=project)

    return render(request, 'project_status.html', {
        'project': project,
        'assigned_workers': assigned_workers,
    })


from django.shortcuts import render, redirect
from .models import OngoingProject

def add_ongoing_project(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        description = request.POST.get('description')
        place = request.POST.get('place')
        image = request.FILES.get('image')

        OngoingProject.objects.create(name=name, description=description, place=place, image=image)
        return redirect('admin_ongoing_project_list')

    return render(request, 'add_ongoing_project.html')

def ongoing_project_list(request):
    projects = OngoingProject.objects.all()
    return render(request, 'index1.html', {'projects': projects})


def admin_ongoing_project_list(request):
    projects = OngoingProject.objects.all()
    return render(request, 'admin_ongoing_project_list.html', {'projects': projects})


# views.py
from django.shortcuts import render
from .models import AssignedWorker

def completed_projects(request):
    completed_assignments = AssignedWorker.objects.filter(status='Completed')
    return render(request, 'completed_projects.html', {'completed_assignments': completed_assignments})


# views.py

from django.shortcuts import render, redirect
from .models import CompletedWork

def add_completed_work(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        description = request.POST.get('description')
        place = request.POST.get('place')
        image = request.FILES.get('image')

        CompletedWork.objects.create(name=name, description=description, place=place, image=image)
        return redirect('completed_work_list')
    return render(request, 'add_completed_work.html')

def completed_work_list(request):
    works = CompletedWork.objects.all().order_by('-created_at')
    return render(request, 'completed_work_list.html', {'works': works})


# views.py

def user_completed_work_list(request):
    works = CompletedWork.objects.all().order_by('-created_at')
    return render(request, 'user_completed_work_list.html', {'works': works})


# views.py

from django.shortcuts import render, redirect


# views.py

from django.shortcuts import render, redirect
from .models import  NewProject,Report

def add_report(request):
    projects = NewProject.objects.all()
    if request.method == 'POST':
        project_id = request.POST.get('project')
        name = request.POST.get('name')
        price = request.POST.get('price')
        quantity = request.POST.get('quantity')

        prj = NewProject.objects.get(id=project_id)
        print("r",prj)
        vv=Report(project=prj, name=name, price=price, quantity=quantity)
        vv.save()
        return redirect('report_list')

    return render(request, 'add_report.html', {'projects': projects})

# views.py

from django.shortcuts import render
from .models import Report

# def report_list(request):
#     reports = Report.objects.select_related('project').all().order_by('-created_at')
#     return render(request, 'report_list.html', {'reports': reports})

def report_list(request):
    # Get all reports with related project data in a single query
    reports = Report.objects.select_related('project').all().order_by('-created_at')
    
    # Get unique projects for the filter dropdown
    projects = NewProject.objects.all().order_by('name')
    
    # Context dictionary with both reports and projects
    context = {
        'reports': reports,
        'projects': projects,
    }
    
    return render(request, 'report_list.html', context)

# views.py
from django.shortcuts import render, redirect
from django.contrib import messages
from .models import Feedback

def submit_feedback(request):
    if request.method == 'POST':
        name = request.POST['name']
        message = request.POST['message']
        rating = request.POST['rating']
        Feedback.objects.create(name=name, message=message, rating=rating)
        messages.success(request, 'Thank you! Your feedback has been submitted successfully.')
        return redirect('submit_feedback')
    return render(request, 'feedback_form.html')


from django.shortcuts import render
from .models import Feedback

def feedback_list(request):
    feedbacks = Feedback.objects.all().order_by('-created_at')
    return render(request, 'feedback_list.html', {'feedbacks': feedbacks})

def completed_projects_admin(request):
    completed_assignments = AssignedWorker.objects.filter(status='Completed')
    return render(request, 'completed_projects_admin.html', {'completed_assignments': completed_assignments})

def completedworkdlt(request, id):
    work = get_object_or_404(CompletedWork, id=id)
    work.delete()
    return redirect('completed_work_list')

def projectdlt1(request, id):
    project = get_object_or_404(OngoingProject, id=id)
    project.delete()
    messages.success(request, "Ongoing project deleted successfully.")
    return redirect('admin_ongoing_project_list')