from django.contrib import admin
from .models import login,detail,category,vehicle,feedback,complain,booking,payment,contact
class detail_list(admin.ModelAdmin):
    list_display = ['name','email','dob','phone_number','role','gender']
class login_list(admin.ModelAdmin):
    list_display = ['email','password','status']
class category_list(admin.ModelAdmin):
    list_display = ['category_name']
class vehicle_list(admin.ModelAdmin):
    list_display = ['vehicle_name','vehicle_category','vehicle_color','vehicle_price','model_year','vehicle_photo','rc_book','vehicle_number','status']
class feedback_list(admin.ModelAdmin):
    list_display = ['name','vehicle_name','rating','comment']
class complain_list(admin.ModelAdmin):
    list_display = ['name','vehicle_name','timestamp','message']
class booking_list(admin.ModelAdmin):
    list_display = ['login_id','vehicle_name','vehicle_price','start_date','end_date','status']
class payment_list(admin.ModelAdmin):
    list_display=['login_id','booking_id','payment_price']
class contact_list(admin.ModelAdmin):
    list_display = ['name','email','subject','timestamp','message']


admin.site.register(detail,detail_list)
admin.site.register(login,login_list)
admin.site.register(category,category_list)
admin.site.register(vehicle,vehicle_list)
admin.site.register(feedback,feedback_list)
admin.site.register(complain,complain_list)
admin.site.register(booking,booking_list)
admin.site.register(payment,payment_list)
admin.site.register(contact,contact_list)
