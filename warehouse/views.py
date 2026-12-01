from datetime import date, timedelta
from django.db import transaction, IntegrityError
from django.db.models import Count
from django.utils import timezone
from rest_framework import status
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from .models import Location, Pallet, Shuttle, OccupancyHistory, ActivityLog
from .serializers import LocationSerializer, PalletSerializer, ShuttleSerializer, ActivitySerializer
from .permissions import Operator, AdminOnly

@api_view(["GET"])
@permission_classes([])
def health(request): return Response({"status":"ok"})

@api_view(["GET"])
@permission_classes([IsAuthenticated])
def warehouse_map(request):
    return Response(LocationSerializer(Location.objects.order_by("code"),many=True).data)

@api_view(["GET","POST"])
@permission_classes([IsAuthenticated])
def pallets(request):
    if request.method=="GET":
        qs=Pallet.objects.select_related("location").order_by("-created_at")
        return Response(PalletSerializer(qs,many=True).data)
    if request.user.role not in ("admin","technician"):
        return Response({"detail":"Auditors have read-only access."},status=403)
    data=request.data
    required=("pallet_number","barcode","product_name","quantity","location_code")
    missing=[x for x in required if not data.get(x)]
    if missing: return Response({"detail":"Missing fields: "+", ".join(missing)},status=400)
    try: qty=int(data["quantity"])
    except (ValueError,TypeError): return Response({"detail":"Quantity must be a positive integer."},status=400)
    if qty<=0: return Response({"detail":"Quantity must be a positive integer."},status=400)
    with transaction.atomic():
        loc=Location.objects.select_for_update().filter(code=data["location_code"].upper(),is_transfer=False).first()
        if not loc: return Response({"detail":"Select a valid storage location (B1–E5 or A2–A5)."},status=400)
        if Pallet.objects.filter(location=loc,status="stored").exists():
            return Response({"detail":"That location is already occupied."},status=409)
        try:
            p=Pallet.objects.create(pallet_number=data["pallet_number"].strip(),barcode=data["barcode"].strip(),
              product_name=data["product_name"].strip(),quantity=qty,location=loc,status="stored")
        except IntegrityError:
            return Response({"detail":"Pallet number or barcode already exists."},status=409)
        ActivityLog.objects.create(action="LOAD",pallet_number=p.pallet_number,location_code=loc.code,actor=request.user)
    return Response(PalletSerializer(p).data,status=201)

@api_view(["POST"])
@permission_classes([IsAuthenticated])
def unload_pallet(request, pk):
    if request.user.role not in ("admin","technician"):
        return Response({"detail":"Auditors have read-only access."},status=403)
    with transaction.atomic():
        p=Pallet.objects.select_for_update().select_related("location").filter(pk=pk,status="stored").first()
        if not p: return Response({"detail":"Stored pallet not found."},status=404)
        code=p.location.code if p.location else ""
        p.status="unloaded"; p.location=None; p.unloaded_at=timezone.now(); p.save()
        ActivityLog.objects.create(action="UNLOAD",pallet_number=p.pallet_number,location_code=code,actor=request.user)
    return Response({"message":"Pallet unloaded; it has left warehouse stock."})

@api_view(["GET"])
@permission_classes([IsAuthenticated])
def shuttle(request):
    obj=Shuttle.objects.first()
    return Response(ShuttleSerializer(obj).data if obj else {})

@api_view(["GET"])
@permission_classes([IsAuthenticated])
def stats(request):
    occupied=Pallet.objects.filter(status="stored",location__is_transfer=False).count()
    total=Location.objects.filter(is_transfer=False).count()
    return Response({"total":total,"occupied":occupied,"free":total-occupied,"occupancy_percent":round(occupied*100/total,1) if total else 0,
      "active_pallets":occupied,"recent_activity":ActivitySerializer(ActivityLog.objects.order_by("-created_at")[:8],many=True).data})

@api_view(["GET"])
@permission_classes([IsAuthenticated])
def history(request):
    return Response(list(OccupancyHistory.objects.order_by("day").values("day","occupied","free")))

@api_view(["GET","POST","DELETE"])
@permission_classes([IsAuthenticated])
def users(request, pk=None):
    from accounts.models import User
    from django.contrib.auth.password_validation import validate_password
    from django.core.exceptions import ValidationError
    if request.user.role!="admin": return Response({"detail":"Admin access required."},status=403)
    if request.method=="GET":
        return Response([{"id":u.id,"username":u.username,"role":u.role,"is_active":u.is_active} for u in User.objects.all().order_by("username")])
    if request.method=="POST":
        username=request.data.get("username","").strip(); password=request.data.get("password",""); role=request.data.get("role","")
        if not username or len(password)<12 or role not in ("admin","auditor","technician"):
            return Response({"detail":"Username, valid role and password (minimum 12 characters) required."},status=400)
        if User.objects.filter(username=username).exists(): return Response({"detail":"Username already exists."},status=409)
        u=User.objects.create_user(username=username,password=password,role=role)
        return Response({"id":u.id,"username":u.username,"role":u.role},status=201)
    u=User.objects.filter(pk=pk).first()
    if not u: return Response({"detail":"User not found."},status=404)
    if request.method=="DELETE":
        if u==request.user: return Response({"detail":"You cannot deactivate your own account."},status=400)
        u.is_active=False; u.save(update_fields=["is_active"])
        return Response({"message":"User access removed."})
    return Response(status=405)


@api_view(["GET"])
@permission_classes([IsAuthenticated])
def me(request):
    return Response({"username":request.user.username,"role":request.user.role})
