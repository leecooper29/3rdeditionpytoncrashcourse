from django.contrib import admin

#commands 
#python manage.py runserver
#python manage.py makemigrations
#python manage.py createsuperuser

#python manage.py makemigrations learning_logs

#python manage.py migrate
# python manage.py shell

# Register your models here.
from .models import Topic, Entry

admin.site.register(Topic)
admin.site.register(Entry)
