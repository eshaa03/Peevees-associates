from django.db import models

# Create your models here.
class Constructorlogin(models.Model):
    name=models.CharField(max_length=40,null=True,blank=True)
    email=models.EmailField(unique=True,null=True,blank=True)
    phone=models.IntegerField(null=True,blank=True)
    password=models.CharField(max_length=20,null=True,blank=True)

class product(models.Model):
    name=models.CharField(max_length=40,null=True,blank=True)
    image=models.ImageField(upload_to='image/',blank=True,null=True)
    location=models.CharField(max_length=100,null=True,blank=True)
    sector=models.CharField(max_length=45,choices=[('Public','Public'),('Private','Private')])
    description=models.TextField(null=True,blank=True)
    project_type=models.CharField(max_length=45,choices=[('Ongoing','Ongoing'),('Completed','Completed')])

class userreg(models.Model):
    name=models.CharField(max_length=30,blank=True,null=True)
    address=models.CharField(max_length=100,blank=True,null=True)
    email=models.EmailField(unique=True,null=True,blank=True)
    number=models.IntegerField(null=True,blank=True)
    password=models.CharField(max_length=30,blank=True)
    age=models.IntegerField(null=True,blank=True)
    image=models.ImageField(upload_to='userreg_image/',null=True,blank=True)

class Worker(models.Model):
    name = models.CharField(max_length=30, blank=True, null=True)
    address = models.CharField(max_length=100, blank=True, null=True)
    email = models.EmailField(unique=True, null=True, blank=True)
    number = models.CharField(max_length=15, blank=True, null=True)  
    password = models.CharField(max_length=128, blank=True) 
    age = models.IntegerField(null=True, blank=True)
    image = models.ImageField(upload_to='worker_image/', null=True, blank=True)



class WorkerAssign(models.Model):
    worker = models.ForeignKey(Worker, on_delete=models.CASCADE, null=True, blank=True)
    user=models.ForeignKey(userreg,on_delete=models.CASCADE, null=True, blank=True)
    workStatus=(
        ('Not Started','Not Started'),
        ('In Progress','In Progress'),
        ('Cancel','Cancel'),
        ('On Hold','On Hold'),
        ('Completed','Completed'),
    )
    status=models.CharField(max_length=20,choices=workStatus,null=True,blank=True,default='Not Started')
    image=models.FileField(upload_to='wstatus/', null=True, blank=True)
    description=models.CharField(max_length=224, null=True, blank=True)


class NewProject(models.Model):
    user = models.ForeignKey(userreg, on_delete=models.CASCADE, related_name='projects',null=True,blank=True)
    PROJECT_TYPE_CHOICES = [
        ('PWD Roads', 'PWD Roads'),
        ('PWD Buildings', 'PWD Buildings'),
        ('Harbour Engineering', 'Harbour Engineering'),
        ('Irrigation', 'Irrigation'),
        ('Port', 'Port'),
    ]
    
    name = models.CharField(max_length=30, blank=True, null=True)
    image = models.ImageField(upload_to='newproject_image/', null=True, blank=True)
    description = models.TextField(null=True, blank=True)
    location = models.CharField(max_length=100, null=True, blank=True)
    sector = models.CharField(max_length=45, choices=[('Public','Public'),('Private','Private')])
    project_type = models.CharField(
        max_length=50, 
        choices=PROJECT_TYPE_CHOICES,
        null=True,
        blank=True
    )

# models.py
from django.db import models

class Message(models.Model):
    worker = models.ForeignKey('Worker', on_delete=models.CASCADE, related_name='messages')
    project = models.ForeignKey('NewProject', on_delete=models.CASCADE, related_name='messages', null=True, blank=True)
    content = models.TextField()
    sent_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"To {self.worker.name} for {self.project.name if self.project else 'General'} at {self.sent_at}"


# models.py

class AssignedWorker(models.Model):
    STATUS_CHOICES = [
        ('Not Taken', 'Not Taken'),
        ('Taken', 'Taken'),
        ('Started', 'Started'),
        ('In Progress', 'In Progress'),
        ('On Hold', 'On Hold'),
        ('Canceled', 'Canceled'),
        ('Completed', 'Completed'),
    ]
    
    worker = models.ForeignKey(Worker, on_delete=models.CASCADE)
    project = models.ForeignKey(NewProject, on_delete=models.CASCADE)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='Not Taken')

    def __str__(self):
        return f"{self.worker.name} - {self.project.name}"


class OngoingProject(models.Model):
    name = models.CharField(max_length=100)
    description = models.TextField()
    image = models.ImageField(upload_to='ongoing_projects/', null=True, blank=True)
    place = models.CharField(max_length=100)

    def __str__(self):
        return self.name


# models.py

class CompletedWork(models.Model):
    name = models.CharField(max_length=100)
    description = models.TextField()
    place = models.CharField(max_length=100)
    image = models.ImageField(upload_to='completed_works/', null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name



class Report(models.Model):
    project = models.ForeignKey(NewProject, on_delete=models.CASCADE, related_name='reports')  # New FK field
    name = models.CharField(max_length=100,null=True,blank=True)
    price = models.DecimalField(max_digits=10, decimal_places=2,null=True,blank=True)
    quantity = models.PositiveIntegerField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.name} "

# models.py

from django.db import models

class Feedback(models.Model):
    name = models.CharField(max_length=100)
    message = models.TextField()
    rating = models.PositiveIntegerField(choices=[(i, str(i)) for i in range(1, 6)])  # 1 to 5 stars
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.name} - {self.rating} Stars"
