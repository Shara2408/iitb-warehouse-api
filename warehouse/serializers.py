from rest_framework import serializers
from .models import Location, Pallet, Shuttle, ActivityLog
class LocationSerializer(serializers.ModelSerializer):
    pallet=serializers.SerializerMethodField()
    class Meta: model=Location; fields=("id","code","is_transfer","pallet")
    def get_pallet(self,obj):
        p=obj.pallets.filter(status="stored").first()
        return PalletSerializer(p).data if p else None
class PalletSerializer(serializers.ModelSerializer):
    location_code=serializers.CharField(source="location.code",read_only=True,allow_null=True)
    class Meta:
        model=Pallet
        fields=("id","pallet_number","barcode","product_name","quantity","location","location_code","status","created_at","unloaded_at")
        read_only_fields=("id","location_code","status","created_at","unloaded_at")
class ShuttleSerializer(serializers.ModelSerializer):
    class Meta: model=Shuttle; fields=("identifier","status","battery_percent","location")
class ActivitySerializer(serializers.ModelSerializer):
    class Meta: model=ActivityLog; fields=("action","pallet_number","location_code","created_at")
