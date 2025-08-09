from rest_framework import generics, permissions, status
from rest_framework.response import Response
from rest_framework.views import APIView
from django.core.cache import cache
from django.db.models import Q
from django.views.decorators.csrf import csrf_exempt
from django.utils.decorators import method_decorator
from django.http import JsonResponse
from .models import Leave
from .serializers import LeaveSerializer, LeaveListSerializer


# Test view for debugging
@method_decorator(csrf_exempt, name="dispatch")
class TestView(APIView):
    def get(self, request):
        return JsonResponse({"message": "Leave API is working!"})


# 1. Apply Leave
@method_decorator(csrf_exempt, name="dispatch")
class LeaveApplyView(generics.CreateAPIView):
    serializer_class = LeaveSerializer
    permission_classes = [permissions.IsAuthenticated]

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)


# 2. View Leave Status (Employee)
@method_decorator(csrf_exempt, name="dispatch")
class LeaveStatusView(generics.ListAPIView):
    serializer_class = LeaveListSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        return Leave.objects.filter(user=self.request.user).order_by("-applied_at")


# 3. Admin Dashboard - View All Leave Requests
@method_decorator(csrf_exempt, name="dispatch")
class AdminLeaveListView(generics.ListAPIView):
    serializer_class = LeaveListSerializer
    permission_classes = [permissions.IsAdminUser]

    def get_queryset(self):
        status_filter = self.request.query_params.get("status", None)
        queryset = Leave.objects.all().order_by("-applied_at")

        if status_filter:
            queryset = queryset.filter(status=status_filter)

        return queryset


# 4. Approve/Reject Leave (Admin)
@method_decorator(csrf_exempt, name="dispatch")
class LeaveApproveView(APIView):
    permission_classes = [permissions.IsAdminUser]

    def post(self, request):
        leave_id = request.data.get("leave_id")
        action = request.data.get("action")  # 'approve' or 'reject'

        try:
            leave = Leave.objects.get(id=leave_id)
        except Leave.DoesNotExist:
            return Response({"error": "Leave not found"}, status=404)

        if action not in ["approve", "reject"]:
            return Response({"error": "Invalid action"}, status=400)

        leave.status = "approved" if action == "approve" else "rejected"
        leave.save()

        # Redis Integration
        if action == "approve":
            # Add to Redis list of approved leaves
            approved_leaves = cache.get("approved_leaves", [])
            approved_leaves.append(
                {
                    "id": leave.id,
                    "user": leave.user.username,
                    "reason": leave.reason,
                    "start_date": leave.start_date.isoformat(),
                    "end_date": leave.end_date.isoformat(),
                    "approved_at": leave.applied_at.isoformat(),
                }
            )
            cache.set("approved_leaves", approved_leaves, timeout=3600)  # 1 hour cache
        else:
            # Remove from Redis if rejected
            # approved_leaves = cache.get("approved_leaves", [])
            # updated_list = [l for l in approved_leaves if l["id"] != leave.id]
            # cache.set("approved_leaves", updated_list, timeout=3600)
            cache.delete("approved_leaves")

        # Send email notification
        if action == "approve":
            send_leave_approval_email(leave)

        return Response(
            {
                "message": f"Leave {action}d successfully",
                "leave_id": leave.id,
                "status": leave.status,
            }
        )


# 5. Get Approved Leaves from Redis Cache
@method_decorator(csrf_exempt, name="dispatch")
class ApprovedLeavesView(APIView):
    permission_classes = [permissions.IsAdminUser]

    def get(self, request):
        approved_leaves = cache.get("approved_leaves", [])
        return Response(
            {"approved_leaves": approved_leaves, "count": len(approved_leaves)}
        )


# 6. Employee Dashboard - Summary
@method_decorator(csrf_exempt, name="dispatch")
class EmployeeDashboardView(APIView):
    permission_classes = [permissions.IsAuthenticated]

    def get(self, request):
        user = request.user
        total_leaves = Leave.objects.filter(user=user).count()
        pending_leaves = Leave.objects.filter(user=user, status="pending").count()
        approved_leaves = Leave.objects.filter(user=user, status="approved").count()
        rejected_leaves = Leave.objects.filter(user=user, status="rejected").count()

        return Response(
            {
                "total_leaves": total_leaves,
                "pending_leaves": pending_leaves,
                "approved_leaves": approved_leaves,
                "rejected_leaves": rejected_leaves,
            }
        )
