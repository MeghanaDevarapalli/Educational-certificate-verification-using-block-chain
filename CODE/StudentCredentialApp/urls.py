from django.urls import path
from . import views
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
	    path("", views.index, name="index"),
		path("university_signup/", views.university_signup, name="university_signup"),
		path("university_login/", views.university_login, name="university_login"),
        path("company_signup/", views.company_signup, name="company_signup"),
		path("company_login/", views.company_login, name="company_login"),
        path("company_dashboard/", views.company_dashboard, name="company_dashboard"),
		path("university_dashboard/", views.university_dashboard, name="university_dashboard"),
        path("student_login/", views.student_login, name="student_login"),
        path("enroll_student/", views.enroll_student, name="enroll_student"),
        path("ViewStudents/", views.ViewStudents, name="ViewStudents"),
        path("ViewCertificates/", views.ViewCertificates, name="ViewCertificates"),
        path('student_dashboard/', views.student_dashboard, name='student_dashboard'),
        path('revoke-certificate/<int:realId>/', views.revoke_certificate, name='revoke_certificate'),
        path('GrantAccess/', views.GrantAccess, name='GrantAccess'),
        path('AccessOwnCertificate/', views.AccessOwnCertificate, name='AccessOwnCertificate'),
        path('ViewDetails/', views.ViewDetails, name='ViewDetails'),
        path('AccessCertificate/', views.AccessCertificate, name='AccessCertificate'),
        path('SendAccessRequest/', views.SendAccessRequest, name='SendAccessRequest'),
        path('approve-access/<int:request_id>/', views.approve_access, name='approve_access'),
        path('reject-access/<int:request_id>/', views.reject_access, name='reject_access'),
        path('send_request/<str:student_id>/', views.send_request, name='send_request'),

]

if settings.DEBUG:
    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATICFILES_DIRS[0])
