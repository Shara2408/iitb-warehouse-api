from rest_framework.permissions import BasePermission, SAFE_METHODS
class RolePermission(BasePermission):
    allowed_roles=()
    def has_permission(self, request, view):
        return bool(request.user and request.user.is_authenticated and request.user.role in self.allowed_roles)
class AdminOnly(RolePermission):
    allowed_roles=("admin",)
class Operator(RolePermission):
    allowed_roles=("admin","technician")
