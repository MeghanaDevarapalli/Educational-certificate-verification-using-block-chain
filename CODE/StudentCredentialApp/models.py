from django.db import models


from django.db import models

# Model to store the University/Company details
class University(models.Model):
    email = models.CharField(max_length=255)
    address = models.CharField(max_length=255)
    contact = models.CharField(max_length=20)
    username = models.CharField(max_length=255, unique=True)
    password = models.CharField(max_length=255)


class Company(models.Model):
    email = models.CharField(max_length=255)
    address = models.CharField(max_length=255)
    contact = models.CharField(max_length=20)
    username = models.CharField(max_length=255, unique=True)
    password = models.CharField(max_length=255)


# Model to store Enrolled Student details
class EnrollStudent(models.Model):
    university = models.ForeignKey(University, on_delete=models.CASCADE)
    student_id = models.CharField(max_length=50)
    company = models.ForeignKey(Company, on_delete=models.CASCADE)
    student_name = models.CharField(max_length=255)
    university_details = models.CharField(max_length=255)
    course_name = models.CharField(max_length=255)
    joining_date = models.DateField()
    certificate_details = models.TextField()
    certificate = models.FileField(upload_to='static/certificates/', null=True, blank=True)  # Add this line for file upload
    certificate_hash = models.CharField(max_length=255, blank=True, null=True)
    status = models.CharField(max_length=20, default='active')  # Can be 'active' or 'revoked'
    revoked_at = models.DateTimeField(null=True, blank=True)
    qr_code = models.ImageField(upload_to='static/qr_codes/', null=True, blank=True)
    

# Model to store Credential information
class Credential(models.Model):
    student_id = models.CharField(max_length=50, unique=True)
    credential_hash = models.CharField(max_length=255)
    issued_on = models.DateTimeField(auto_now_add=True)


# Model to store access requests made by companies for students
class AccessRequest(models.Model):
    company = models.ForeignKey(Company, on_delete=models.CASCADE)  # Assuming company is a user
    student_id = models.CharField(max_length=100)  # Using CharField for student_id to store the blockchain student ID
    university = models.ForeignKey(University, on_delete=models.CASCADE)
    status = models.CharField(max_length=20, default='pending')  # 'pending', 'approved', 'rejected'
    request_date = models.DateTimeField(auto_now_add=True)

# Model to store the information related to certificate AccessRequest
class CertificateRevocation(models.Model):
    student = models.ForeignKey(EnrollStudent, on_delete=models.CASCADE)
    reason = models.TextField()
    revoked_at = models.DateTimeField(auto_now_add=True)
    certificate_hash = models.CharField(max_length=255)

