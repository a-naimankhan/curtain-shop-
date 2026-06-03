# Create your views here.
from rest_framework.generics import ListAPIView, CreateAPIView
from .models import CurtainFabric, CalculatorLog
from .serializers import CurtainFabricSerializer, CalculatorLogSerializer


class CurtainFabricListView(ListAPIView):
    queryset = CurtainFabric.objects.filter(in_stock=True)
    serializer_class = CurtainFabricSerializer

class AnalyticsCreateView(CreateAPIView):
    queryset = CalculatorLog.objects.all()
    serializer_class = CalculatorLogSerializer