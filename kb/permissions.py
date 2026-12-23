from rest_framework.permissions import BasePermission

from accounts.models import Company


class IsAdminUser(BasePermission):
    message = "Only platform admins can access this endpoint."

    def has_permission(self, request, view):
        company = getattr(request.user, "company", None)
        return company is not None and company.role == Company.Role.ADMIN
