from django.urls import path
from .views import CurtainFabricListView, AnalyticsCreateView

urlpatterns = [

    path('v1/curtains/', CurtainFabricListView.as_view(), name='curtain-list-v1'),
    path('v1/analytics/', AnalyticsCreateView.as_view(), name='analytics-create-v1'),
]