from django.shortcuts import render, redirect, get_object_or_404
import hashlib
from django.core.files.storage import FileSystemStorage
from .models import *
from django.utils.dateparse import parse_date
import hashlib
import qrcode
from io import BytesIO
from django.shortcuts import render, redirect
from django.utils.dateparse import parse_date
from django.core.files.storage import FileSystemStorage
from django.contrib import messages


def university_signup(request):
    if request.method == "POST":
        email = request.POST.get("email")
        address = request.POST.get("address")
        contact = request.POST.get("contact")
        username = request.POST.get("username")
        password = request.POST.get("password")

        if University.objects.filter(username=username).exists():
            return render(
                request,
                "university/university_signup.html",
                {"error": "Username already exists"},
            )

        new_company = University(
            email=email,
            address=address,
            contact=contact,
            username=username,
            password=password,
        )
        new_company.save()

        return redirect("university_login")

    return render(request, "university/university_signup.html")


from django.contrib.auth import authenticate, login


def university_login(request):
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")
        university = University.objects.filter(username=username).first()
        if university:
            if password == university.password:
                request.session["university_id"] = university.id
                request.session["university_username"] = university.username
                request.session["user_email"] = university.email
                print(request.session["university_username"])
                return redirect("university_dashboard")

            else:
                return render(
                    request,
                    "university/university_login.html",
                    {"error": "Invalid username or password."},
                )
        else:
            return render(
                request,
                "university/university_login.html",
                {"error": "Invalid username or password."},
            )

    return render(request, "university/university_login.html")


def university_dashboard(request):
    return render(request, "university/university_dashboard.html")


def company_dashboard(request):
    return render(request, "company/company_dashboard.html")


def index(request):
    return render(request, "homepage/index.html")


def company_signup(request):
    if request.method == "POST":
        email = request.POST.get("email")
        address = request.POST.get("address")
        contact = request.POST.get("contact")
        username = request.POST.get("username")
        password = request.POST.get("password")

        if Company.objects.filter(username=username).exists():
            return render(
                request, "company_signup.html", {"error": "Username already exists"}
            )

        new_company = Company(
            email=email,
            address=address,
            contact=contact,
            username=username,
            password=password,
        )
        new_company.save()
        return redirect("company_login")

    return render(request, "company/company_signup.html")


def company_login(request):
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")
        company = Company.objects.filter(username=username).first()
        if company:
            if password == company.password:
                request.session["company_id"] = company.id
                request.session["company_username"] = company.username
                request.session["user_email"] = company.email
                print(request.session["company_username"])
                return redirect("company_dashboard")

            else:
                return render(
                    request,
                    "company/company_login.html",
                    {"error": "Invalid username or password."},
                )
        else:
            return render(
                request,
                "company/company_login.html",
                {"error": "Invalid username or password."},
            )
    return render(request, "company/company_login.html")


def student_login(request):
    if request.method == "POST":
        student_id = request.POST.get("username")
        university_id = request.session.get("university_id")
        if not university_id:
            messages.error(request, "No university session found.")
            return redirect("university_login")
        student_data_list = retriveData()
        print(student_data_list, "VDHXVHCH")
        student = None
        for student_record in student_data_list:
            if student_record["student_id"] == student_id:
                student = student_record
                print(student, "kavya")
                break
        if student:
            request.session["student_id"] = student["student_id"]
            return redirect("student_dashboard")
        else:
            messages.error(request, "Student not found in blockchain records.")

    return render(request, "student/student_login.html")


def generate_certificate_hash(student_id, certificate_details):
    """Generate a unique hash for the certificate."""
    unique_string = f"{student_id}-{certificate_details}"
    return hashlib.sha256(unique_string.encode("utf-8")).hexdigest()


def generate_qr_code(student_data):
    """Generate a QR code with all student details encoded in it."""
    qr_data = (
        f"Student Name: {student_data['student_name']}\n"
        f"Student ID: {student_data['student_id']}\n"
        f"University: {student_data['school_details']}\n"
        f"Course: {student_data['course_name']}\n"
        f"Joining Date: {student_data['joining_date']}\n"
        f"Certificate Details: {student_data['certificate_details']}\n"
        f"Certificate Hash: {student_data['certificate_hash']}\n"
        f"Certificate Status: {student_data['status']}"
    )
    qr = qrcode.make(qr_data)
    qr_image = BytesIO()
    qr.save(qr_image, "PNG")
    qr_image.seek(0)
    return qr_image




from .logic import *
from django.core.files.base import ContentFile
import os
from django.conf import settings
from django.utils import timezone


def enroll_student(request):
    if request.method == "POST":
        student_id = request.POST.get("student_id")
        student_name = request.POST.get("student_name")
        university_details = request.POST.get("university_details")
        course_name = request.POST.get("course_name")
        joining_date = request.POST.get("joining_date")
        certificate_details = request.POST.get("certificate_details")
        certificate = request.FILES.get("certificate")
        university = request.session.get("university_id")

        if (
            not student_id
            or not student_name
            or not university_details
            or not course_name
            or not university
            or not joining_date
            or not certificate_details
        ):
            return render(
                request,
                "university/enroll_student.html",
                {"error": "All fields are required"},
            )
        joining_date = parse_date(joining_date)

        if not joining_date:
            return render(
                request,
                "university/enroll_student.html",
                {"error": "Invalid joining date format"},
            )
        certificate_hash = generate_certificate_hash(
            student_id,
            certificate_details
        )

        status = "Certificate is Valid"
        student_data = {
            "student_name": student_name,
            "student_id": student_id,
            "school_details": university_details,
            "course_name": course_name,
            "joining_date": joining_date.strftime("%Y-%m-%d"),
            "certificate_details": certificate_details,
            "certificate_hash": certificate_hash,
            'status':status,
        }
        qr_code_image = generate_qr_code(student_data)

        fs = FileSystemStorage(location="static/qr_codes/")

        filename = f"{certificate_hash}_qr.png"
        fs.save(filename, qr_code_image)

        qr_code_path = f"qr_codes/{filename}"

        qr_code_image = generate_qr_code(student_data)
        fs = FileSystemStorage(location="static/qr_codes/")
        filename = f"{certificate_hash}_qr.png"
        fs.save(filename, qr_code_image)
        qr_code_path = f"qr_codes/{filename}"
        certificate_path = "No Path"
        if certificate:
            fs_cert = FileSystemStorage(location="static/certificates/")
            cert_filename = f"{certificate_hash}_certificate.png"
            fs_cert.save(cert_filename, certificate)
            certificate_path = f"certificates/{cert_filename}"

        blockchain_data = {
            "student_id": student_id,
            "student_name": student_name,
            "university_details": university_details,
            "course_name": course_name,
            "joining_date": joining_date.strftime("%Y-%m-%d"),
            "certificate_details": certificate_details,
            "certificate_hash": certificate_hash,
            "qr_code_path": qr_code_path,
            "certificate_path": certificate_path,
            "status": "active",
            "university_id": university,
        }

        blockchain_response = addData(blockchain_data)
        print(f"Blockchain Response: {blockchain_response}")
        messages.success(
            request, "Student enrolled successfully and data stored on the blockchain!"
        )
        return redirect("enroll_student")

    return render(request, "university/enroll_student.html")


def ViewCertificates(request):
    university_id = request.session.get("university_id")
    certificates = retriveData()
    print(certificates)
    certificates = [cert for cert in certificates if cert['university_id'] == university_id]
    for i in certificates:
        university = get_object_or_404(University, id=i['university_id'])
        i['nameOf'] = university.username
    return render(request, "university/ViewCertificates.html", {"certificates": certificates})


def ViewStudents(request):
    university_id = request.session.get("university_id")
    if university_id:
        university = get_object_or_404(University, id=university_id)
        students = [student for student in retriveData() if student['university_id'] == university_id]
        for student in students:
            uni = get_object_or_404(University, id=student['university_id'])
            student['nameOf'] = uni.username
    else:
        students = retriveData()
        university = None
    print(students)
    return render(request,"university/ViewStudents.html",{"students": students, "university": university})


def revoke_certificate(request, realId):
    for i in retriveData():
        if realId == i["realId"]:
            i["status"] = "revoked"
            updateViewPoint(int(realId), i)
    return redirect("ViewCertificates")



def student_dashboard(request):
    return render(request, "student/student_dashboard.html")


def SendAccessRequest(request):
    company_id = request.session.get("company_id")
    company = get_object_or_404(Company, id=company_id)
    certificates = retriveData()  # list of dicts
    existing_requests = AccessRequest.objects.filter(company=company)
    request_lookup = {}
    for req in existing_requests:
        request_lookup[req.student_id] = req.__dict__.copy()
        request_lookup[req.student_id].pop('_state', None)
    student_data_list = retriveData()
    for cert in certificates:
        university = get_object_or_404(University, id=cert['university_id'])
        cert['nameOf'] = university.username
        student = None
        student_id = cert.get('student_id')
        if student_id:
            for student_record in student_data_list:
                if student_record.get("student_id") == student_id:
                    if student_record.get("status") == "revoked":
                        cert['student_error'] = "Student status is revoked."
                        break
                    elif student_record.get("status") == "active":
                        student = student_record
                        break
        if not student and 'student_error' not in cert:
            cert['student_error'] = "Student not found or inactive."
        cert['student_requests'] = request_lookup.get(student_id, None)
    certificates = [cert for cert in certificates if 'student_error' not in cert or cert['student_error'] != "Student status is revoked."]
    return render(request, "company/SendAccessRequest.html", {
        "certificates": certificates,
        "company": company,
    })

def send_request(request, student_id):
    company_id = request.session.get("company_id", "0")
    if not company_id:
        messages.error(request, "Your account does not have a company associated.")
        return redirect("SendAccessRequest")
    company = get_object_or_404(Company, id=company_id)
    student_data_list = retriveData()
    student = None
    for student_record in student_data_list:
        if student_record["student_id"] == student_id:
            if student_record["status"] == "active":
                student = student_record
                break
    if not student:
        messages.error(request, "Student not found or inactive.")
        return redirect("SendAccessRequest")
    existing_request = AccessRequest.objects.filter(
        student_id=student["student_id"], company=company
    ).first()
    if existing_request:
        messages.info(
            request, f"Request already exists with status: {existing_request.status}"
        )
        return redirect("SendAccessRequest")
    try:
        print("i am in ,sdkfghsjkdfhsjkdfhsjkdf ksjdfdh", student["university_id"])
        AccessRequest(
            student_id=student[
                "student_id"
            ],
            university=get_object_or_404(
                University, id=int(student["university_id"])
            ),
            company=company,
            status="pending",
        ).save()
        messages.success(
            request, f"Access request sent successfully for {student['student_name']}."
        )
    except Exception as e:
        messages.error(request, f"Error creating access request: {e}")

    return redirect("SendAccessRequest")

def AccessCertificate(request):
    data = retriveData()
    approved_data = []
    for student in data:
        print(student)
        if student.get("status") == "active":
            access_request = AccessRequest.objects.filter(
                student_id=student['student_id'], status="approved"
            ).first()
            if access_request:
                approved_data.append(
                    {
                        "student_id": student['student_id'],
                        "student_name": student['student_name'],
                        "university_details": student['university_details'],
                        "course_name": student['course_name'],
                        "joining_date": student['joining_date'],
                        "certificate_details": student['certificate_details'],
                        "certificate_path": student['certificate_path'],
                        "certificate_hash": student['certificate_hash'],
                        "qr_code_path": student['qr_code_path'],
                    }
                )

    return render(request, "company/AccessCertificate.html", {"data": approved_data})

def AccessOwnCertificate(request):
    university_id = request.session.get("university_id")
    student_id = request.session.get("student_id")
    student_data = retriveData()
    certificates = None
    for student_record in student_data:
        if student_record["student_id"] == student_id:
            if student_record["status"] == "active":
                certificates = student_record
                break

    if certificates:
        university = get_object_or_404(University, id=certificates['university_id'])
        certificates['nameOf'] = university.username  # Attach university name to the certificate
        
        return render(
            request, "student/AccessOwnCertificate.html", {"certificates": certificates}
        )
    else:
        return render(
            request,
            "student/AccessOwnCertificate.html",
            {"message": "Student record does not exist or is revoked"},
        )
def GrantAccess(request):
    student_id = request.session.get("student_id")
    access_requests = AccessRequest.objects.filter(student_id=student_id)

    return render(
        request, "student/GrantAccess.html", {"access_requests": access_requests}
    )

def approve_access(request, request_id):
    access_request = AccessRequest.objects.get(id=request_id)
    access_request.status = "approved"
    access_request.save()
    return redirect("GrantAccess")

def reject_access(request, request_id):
    access_request = AccessRequest.objects.get(id=request_id)
    access_request.status = "rejected"
    access_request.save()
    return redirect("GrantAccess")

def ViewDetails(request):
    student_id = request.session.get("student_id")
    student_data = retriveData()
    certificate = None
    certificates = []
    for student_record in student_data:
        if student_record["student_id"] == student_id:
            if student_record["status"] == "active":
                certificate = student_record
                certificates.append(certificate)
                break

    if certificates:
        for i in certificates:
            university = get_object_or_404(University, id=i['university_id'])
            i['nameOf'] = university.username

        return render(request, "student/ViewDetails.html", {"student": certificates[0]})
    else:
        return render(
            request,
            "student/ViewDetails.html",
            {"message": "Student record does not exist or is revoked"},
        )