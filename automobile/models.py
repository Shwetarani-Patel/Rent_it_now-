from django.db import models
from django.utils.safestring import mark_safe
Status=[
    ('0','Inactive'),
    ('1','Active')
]
Role=[
    ('User','User'),
    ('Renter','Renter')
]
Gender=[
    ('Male','Male'),
    ('Female','Female')
]
Category=[
    ('Two-wheeler','Two-wheeler'),
    ('Four-wheeler','Four-wheeler')
]
class login(models.Model):
    email=models.EmailField()
    password=models.CharField(max_length=10)
    status=models.CharField(max_length=1,choices=Status)
    def __str__(self):
        return self.email
class detail(models.Model):
    name=models.CharField(max_length=50)
    email=models.EmailField()
    dob=models.DateField()
    phone_number=models.BigIntegerField()
    role=models.CharField(max_length=6,choices=Role)
    gender=models.CharField(max_length=6,choices=Gender)
    password=models.CharField(max_length=30,null=True)
    def __str__(self):
        return self.name



class category(models.Model):
    category_name=models.CharField(max_length=15,choices=Category)
    def __str__(self):
        return self.category_name

class vehicle(models.Model):
    vehicle_name=models.CharField(max_length=15)
    vehicle_category=models.CharField(max_length=30)
    vehicle_color=models.CharField(max_length=10)
    vehicle_number=models.CharField(max_length=10)
    vehicle_image=models.ImageField(upload_to='photos')
    rc_book=models.ImageField(upload_to='photos')
    vehicle_price=models.IntegerField()
    model_year=models.IntegerField(null=True)
    speed=models.IntegerField(null=True)
    status=models.CharField(max_length=30,choices=Status,null=True)
    def __str__(self):
        return self.vehicle_name

    def vehicle_photo(self):
        return mark_safe('<img src="{}" width="100"/>'.format(self.vehicle_image.url))

    vehicle_photo.allow_tags = True
class feedback(models.Model):
    name=models.ForeignKey(detail,on_delete=models.CASCADE)
    vehicle_name=models.ForeignKey(vehicle,on_delete=models.CASCADE)
    rating=models.IntegerField()
    comment=models.TextField()
class complain(models.Model):
    name=models.ForeignKey(detail,on_delete=models.CASCADE)
    vehicle_name=models.ForeignKey(vehicle,on_delete=models.CASCADE)
    timestamp=models.DateTimeField(auto_now_add=True,editable=False)
    message=models.TextField()
class contact(models.Model):
    name=models.CharField(max_length=30)
    email=models.EmailField()
    subject=models.CharField(max_length=50,null=True)
    message=models.TextField()
    timestamp=models.DateTimeField(auto_now_add=True,editable=False)
class booking(models.Model):
    login_id=models.ForeignKey(login,on_delete=models.CASCADE)
    vehicle_name=models.ForeignKey(vehicle,on_delete=models.CASCADE)
    vehicle_price=models.FloatField()
    start_date=models.DateTimeField()
    end_date=models.DateTimeField()
    status=models.CharField(max_length=8,choices=Status)
class payment(models.Model):
    login_id=models.ForeignKey(login,on_delete=models.CASCADE)
    booking_id=models.ForeignKey(booking,on_delete=models.CASCADE)
    payment_price=models.FloatField()
