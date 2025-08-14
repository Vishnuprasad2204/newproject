from django.db import models

# Create your models here.
class StudentInfo(models.Model):
    f_name=models.CharField(max_length=15)
    l_name=models.CharField(max_length=15)
    mobile=models.IntegerField()
    email=models.CharField(max_length=15)
    dob=models.CharField(max_length=10)


class RegisterModel(models.Model):
    Name = models.CharField(max_length=10)
    Mobile = models.IntegerField()
    Adress = models.CharField(max_length=15)
    Email = models.EmailField()
    password = models.CharField(max_length=15)

    def __str__(self):
        return self.Name


class CustomerDetails(models.Model):
    cus_name = models.CharField(max_length=10)
    cus_id = models.IntegerField()
    cus_mobile = models.IntegerField()
    cus_adress = models.CharField(max_length=15)
    cus_salary = models.IntegerField()


class Student(models.Model):
    firstname=models.CharField(max_length=15)
    lastname=models.CharField(max_length=15)
    mobile=models.IntegerField()
    email=models.CharField(max_length=15)
    address=models.CharField(max_length=20)

    def __str__(self):
        return self.firstname
    

class Customer(models.Model):
    First_name = models.CharField(max_length=15)
    Last_name = models.CharField(max_length=15)
    phone = models.IntegerField()
    email = models.CharField(max_length=15)
    place= models.CharField(max_length=10)


class Book(models.Model):
    book_name = models.CharField(max_length=20)
    count = models.IntegerField()
    price = models.IntegerField()

    def __str__(self):
        return self.book_name