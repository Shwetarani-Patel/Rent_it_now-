from django.shortcuts import render,redirect
from .models import contact,login,vehicle,detail
from django.contrib import messages
# Create your views here.


def aboutpage(request):
    return render(request,"about.html")

def loginpage(request):
    return render(request,"login.html")
def fetchlogin(request):
    uname=request.POST.get("text")
    upass=request.POST.get("password")
    insert_login=login(email=uname,password=upass)
    insert_login.save()
    return render(request,"login.html")
def signuppage(request):
    return render(request,"signup.html")

def fetchreg(request):
    uname=request.POST.get("text")
    uemail=request.POST.get("email")
    udob=request.POST.get("date")
    uphone=request.POST.get("phone")
    upass=request.POST.get("password")
    urole=request.POST.get("role")
    ugender=request.POST.get("gender")
    insert_reg=detail(name=uname,email=uemail,dob=udob,phone_number=uphone,role=urole,gender=ugender,password=upass)
    insert_reg.save()
    return render(request,"login.html")
def bookingpage(request):
    return render(request,"booking.html")
def carpage(request):
    alldata = vehicle.objects.all()
    # print(alldata)
    context = {
        "data": alldata
    }
    return render(request,"car.html",context)
def contactpage(request):
    return render(request,"contact.html")
def fetchcontact(request):
    contactname = request.POST.get("contact_name")
    contactemail = request.POST.get("contact_email")
    contactsubject = request.POST.get("contact_subject")
    contactmsg = request.POST.get("contact_msg")
    # print(contactname,contactemail,contactmsg,contactsubject)
    insert_contact=contact(name=contactname,email=contactemail,subject=contactsubject,message=contactmsg)
    insert_contact.save()
    return render(request,"contact.html")
def detailpage(request):
    # alldata = vehicle.objects.all()
    # # print(alldata)
    # context = {
    #     "data": alldata
    # }
    # return render(request, "index.html", context)
    return render(request,"index.html")
def indexpage(request):
    return render(request,"index.html")
def servicepage(request):
    return render(request,"service.html")
def teampage(request):
    return render(request,"team.html")
def testimonialpage(request):
    return render(request,"testimonial.html")
def addvehiclepage(request):
    return render(request,"addvehicle.html")
def fetchvehicle(request):
    name=request.POST.get("name")
    category = request.POST.get("category")
    color = request.POST.get("color")
    number = request.POST.get("number")
    image = request.FILES["image"]
    rc_book = request.POST.get("rc-book")
    price = request.POST.get("price")
    year = request.POST.get("year")
    speed=request.POST.get("speed")
    add_vehicle=vehicle(vehicle_name=name,vehicle_category=category,speed=speed,vehicle_color=color,vehicle_number=number,vehicle_image=image,rc_book=rc_book,vehicle_price=price,model_year=year)
    add_vehicle.save()
    return render(request,"addvehicle.html")

def checklogin(request):
    uemail = request.POST.get("email")
    upass = request.POST.get("password")
    try:
        checkdata=detail.objects.get(email=uemail,password=upass)
        request.session["logid"] = checkdata.id
        request.session["logname"] = checkdata.name
        request.session["logemail"] = checkdata.email
        request.session.save()
    except:
        checkdata=None
    if checkdata is not None:
        return redirect("/")
    else:
        messages.error(request,"Incorrect email address or password.")
    return render(request,"login.html")

def logout(request):
    try:
        del request.session["logid"]
        del request.session["logname"]
        del request.session["logemail"]
    except:
        pass
    return render(request,"login.html")

def singlevehicle(request,pid):
    getdata=vehicle.objects.get(id=pid)
    print(getdata)
    context={
        "singledata":getdata
    }
    return render(request,"singlevehicle.html",context)


