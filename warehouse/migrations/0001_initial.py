from django.conf import settings
from django.db import migrations, models
import django.db.models.deletion
class Migration(migrations.Migration):
    initial=True
    dependencies=[migrations.swappable_dependency(settings.AUTH_USER_MODEL)]
    operations=[
      migrations.CreateModel(name="Location",fields=[("id",models.BigAutoField(auto_created=True,primary_key=True,serialize=False,verbose_name="ID")),("code",models.CharField(max_length=2,unique=True)),("is_transfer",models.BooleanField(default=False))]),
      migrations.CreateModel(name="Shuttle",fields=[("id",models.BigAutoField(auto_created=True,primary_key=True,serialize=False,verbose_name="ID")),("identifier",models.CharField(default="SH-001",max_length=40,unique=True)),("status",models.CharField(default="Available",max_length=40)),("battery_percent",models.PositiveSmallIntegerField(default=85)),("location",models.CharField(default="A1",max_length=2))]),
      migrations.CreateModel(name="OccupancyHistory",fields=[("id",models.BigAutoField(auto_created=True,primary_key=True,serialize=False,verbose_name="ID")),("day",models.DateField(unique=True)),("occupied",models.PositiveSmallIntegerField()),("free",models.PositiveSmallIntegerField())]),
      migrations.CreateModel(name="Pallet",fields=[("id",models.BigAutoField(auto_created=True,primary_key=True,serialize=False,verbose_name="ID")),("pallet_number",models.CharField(max_length=60,unique=True)),("barcode",models.CharField(max_length=100,unique=True)),("product_name",models.CharField(max_length=160)),("quantity",models.PositiveIntegerField()),("status",models.CharField(choices=[("stored","Stored"),("unloaded","Unloaded")],default="stored",max_length=20)),("created_at",models.DateTimeField(auto_now_add=True)),("unloaded_at",models.DateTimeField(blank=True,null=True)),("location",models.ForeignKey(blank=True,null=True,on_delete=django.db.models.deletion.SET_NULL,related_name="pallets",to="warehouse.location"))]),
      migrations.CreateModel(name="ActivityLog",fields=[("id",models.BigAutoField(auto_created=True,primary_key=True,serialize=False,verbose_name="ID")),("action",models.CharField(max_length=20)),("pallet_number",models.CharField(max_length=60)),("location_code",models.CharField(max_length=2)),("created_at",models.DateTimeField(auto_now_add=True)),("actor",models.ForeignKey(null=True,on_delete=django.db.models.deletion.SET_NULL,to=settings.AUTH_USER_MODEL))])
    ]
