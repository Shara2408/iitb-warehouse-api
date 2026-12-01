from django.contrib import admin
from django.urls import path, include
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView
from warehouse.views import health
urlpatterns = [
 path("admin/",admin.site.urls), path("health/",health),
 path("api/auth/login/",TokenObtainPairView.as_view(),name="token_obtain_pair"),
 path("api/auth/refresh/",TokenRefreshView.as_view(),name="token_refresh"),
 path("api/",include("warehouse.urls")),
]
