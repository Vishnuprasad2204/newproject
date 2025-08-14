import os
os.environ.setdefault("DJANGO_SETTINGS_MODULE","creation.settings")

import django
django.setup()

from demo.models import Student
from faker import Faker
faker=Faker()
from random import *

def fakedata():
    first_name=faker.name()
    last_name=faker.name()
    mob=randint(7000000000,9000000000)
    em=faker.email()
    add=faker.city()
    stu=Student.objects.get_or_create(
        firstname=first_name,lastname=last_name,mobile=mob,email=em,address=add)
    
fakedata()