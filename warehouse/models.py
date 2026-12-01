from django.conf import settings
from django.db import models
class Location(models.Model):
    code=models.CharField(max_length=2,unique=True)
    is_transfer=models.BooleanField(default=False)
    def __str__(self): return self.code
class Pallet(models.Model):
    STATUS=(("stored","Stored"),("unloaded","Unloaded"))
    pallet_number=models.CharField(max_length=60,unique=True)
    barcode=models.CharField(max_length=100,unique=True)
    product_name=models.CharField(max_length=160)
    quantity=models.PositiveIntegerField()
    location=models.ForeignKey(Location,null=True,blank=True,on_delete=models.SET_NULL,related_name="pallets")
    status=models.CharField(max_length=20,choices=STATUS,default="stored")
    created_at=models.DateTimeField(auto_now_add=True)
    unloaded_at=models.DateTimeField(null=True,blank=True)
class Shuttle(models.Model):
    identifier=models.CharField(max_length=40,unique=True,default="SH-001")
    status=models.CharField(max_length=40,default="Available")
    battery_percent=models.PositiveSmallIntegerField(default=85)
    location=models.CharField(max_length=2,default="A1")
class OccupancyHistory(models.Model):
    day=models.DateField(unique=True)
    occupied=models.PositiveSmallIntegerField()
    free=models.PositiveSmallIntegerField()
class ActivityLog(models.Model):
    action=models.CharField(max_length=20)
    pallet_number=models.CharField(max_length=60)
    location_code=models.CharField(max_length=2)
    actor=models.ForeignKey(settings.AUTH_USER_MODEL,null=True,on_delete=models.SET_NULL)
    created_at=models.DateTimeField(auto_now_add=True)
