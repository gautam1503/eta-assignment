from django.urls import path
from .views import (
    LeaveApplyView,
    LeaveStatusView,
    LeaveApproveView,
    AdminLeaveListView,
    ApprovedLeavesView,
    EmployeeDashboardView,
    TestView,
)

urlpatterns = [
    # Test endpoint
    path("test/", TestView.as_view(), name="leave-test"),
    # Employee endpoints
    path("apply/", LeaveApplyView.as_view(), name="leave-apply"),
    path("status/", LeaveStatusView.as_view(), name="leave-status"),
    path("dashboard/", EmployeeDashboardView.as_view(), name="employee-dashboard"),
    # Admin endpoints
    path("admin/list/", AdminLeaveListView.as_view(), name="admin-leave-list"),
    path("approve/", LeaveApproveView.as_view(), name="leave-approve"),
    path("approved/", ApprovedLeavesView.as_view(), name="approved-leaves"),
]
