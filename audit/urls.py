from django.urls import path
from .views import ActivityLogListView, ActivityLogSummaryView

urlpatterns = [
    path('activity/', ActivityLogListView.as_view(), name='activity-logs'),
    path('activity/summary/', ActivityLogSummaryView.as_view(), name='activity-summary'),
]