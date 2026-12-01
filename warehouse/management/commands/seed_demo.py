import os
from datetime import date, timedelta
from django.core.management.base import BaseCommand
from accounts.models import User
from warehouse.models import Location, Shuttle, OccupancyHistory, Pallet
class Command(BaseCommand):
    help="Idempotently create warehouse locations, demo users, shuttle and sample history."
    def handle(self,*args,**kwargs):
        for row in range(1,6):
            for col in "ABCDE":
                code=f"{col}{row}"
                Location.objects.get_or_create(code=code,defaults={"is_transfer":code=="A1"})
        Shuttle.objects.get_or_create(identifier="SH-001",defaults={"status":"Available","battery_percent":85,"location":"A1"})
        configs=[
          ("ADMIN","demo_admin","admin"),("AUDITOR","demo_auditor","auditor"),("TECHNICIAN","demo_technician","technician")]
        for env,user,role in configs:
            username=os.getenv(f"EVAL_{env}_USERNAME",user)
            password=os.getenv(f"EVAL_{env}_PASSWORD","LocalDemoPass123!")
            obj,created=User.objects.get_or_create(username=username,defaults={"role":role})
            obj.role=role; obj.is_active=True
            if created or os.getenv(f"EVAL_{env}_PASSWORD"): obj.set_password(password)
            obj.save()
        # Sample stock only when there are no pallet records; safe to rerun.
        if not Pallet.objects.exists():
            for i,code in enumerate(["B1","C1","D1","E1","A2","B2","C2","D2"],1):
                Pallet.objects.create(pallet_number=f"DEMO-{i:03}",barcode=f"DEMO-BAR-{i:03}",product_name="Sample Components",quantity=i*10,location=Location.objects.get(code=code))
        today=date.today()
        for offset,occupied in enumerate([10,12,14,16,13,15,8]):
            day=today-timedelta(days=6-offset)
            OccupancyHistory.objects.get_or_create(day=day,defaults={"occupied":occupied,"free":24-occupied})
        self.stdout.write(self.style.SUCCESS("Demo warehouse data is ready."))
