from django.urls import path
from . import views
urlpatterns=[
 path("auth/me/",views.me),
 path("warehouse/map/",views.warehouse_map),
 path("pallets/",views.pallets),
 path("pallets/<int:pk>/unload/",views.unload_pallet),
 path("shuttle/",views.shuttle),
 path("dashboard/stats/",views.stats),
 path("dashboard/history/",views.history),
 path("users/",views.users),
 path("users/<int:pk>/",views.users),
]
