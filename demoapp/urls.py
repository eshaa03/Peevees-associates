from django.urls import path
from .import views

urlpatterns=[
    path('',views.index,name='indexpage'),
    path('constructor/',views.constructor,name='constructor'),
    path('adminpage/',views.adminpage,name='adminpage'),
    path('adminlogin/',views.adminlogin,name='adminlogin'),

    path('addproduct/',views.addproduct,name='addproduct'),
    path('userreg/',views.user_reg,name='user_reg'),
    path('userlogin/',views.login,name='userlogin'),
    path('home/',views.home,name='home'),
    path('logout/',views.logout,name='logout'),
    path('worker/',views.register_worker,name='worker'),
    path('workerlogin/',views.worker_login,name='workerlogin'),
    path('workerhome/',views.workerhome,name='workerhome'),
    path('userlist/',views.userlist,name='userlist'),
    path('workerlist/',views.workerlist,name='workerlist'),
    path('add_project/',views.add_project,name='add_project'),
    path('user_projectlist/',views.user_projectlist,name='user_projectlist'),
    path('userdlt/<int:id>/',views.userdlt,name='userdlt'),
    path('workerdlt/<int:id>/',views.workerdlt,name='workerdlt'),
    path('projectdlt/<int:id>/',views.projectdlt,name='projectdlt'),
    path('projectdlt1/<int:id>/',views.projectdlt1,name='projectdlt1'),

    path('projectsonadmin/',views.projectsonadmin,name='projectsonadmin'),
    path('assign_workers/<int:project_id>/', views.assign_workers, name='assign_workers'),
   
    
    path('worker_messages/', views.worker_messages, name='worker_messages'),
    path('send_message/<int:worker_id>/<int:project_id>/', views.send_message, name='send_message'),

 

    path('update_status/<int:project_id>/', views.update_status, name='update_status'),

    path('projectstatus/<int:project_id>/', views.project_status_view, name='project_status'),

    path('add_ongoing_project/', views.add_ongoing_project, name='add_ongoing_project'),
    path('index1/', views.ongoing_project_list, name='index1'),
    path('admin_ongoing_projects/', views.admin_ongoing_project_list, name='admin_ongoing_project_list'),

    path('completed_projects/', views.completed_projects, name='completed_projects'),

    path('add_completed_work/', views.add_completed_work, name='add_completed_work'),
    path('completed_work_list/', views.completed_work_list, name='completed_work_list'),
    path('user_completed_work_list/', views.user_completed_work_list, name='user_completed_work_list'),

    path('add_report/', views.add_report, name='add_report'),

    path('report_list/', views.report_list, name='report_list'),

    path('feedback/', views.submit_feedback, name='submit_feedback'),

    path('feedback_list/', views.feedback_list, name='feedback_list'),

    path('adminpage/', views.adminpage, name='adminpage'),

    path('completed_projects_admin/', views.completed_projects_admin, name='completed_projects_admin'),

    path('completedworkdlt/<int:id>/', views.completedworkdlt, name='completedworkdlt'),

    path('projectdlt1/<int:id>/', views.projectdlt1, name='projectdlt1'),


]



 