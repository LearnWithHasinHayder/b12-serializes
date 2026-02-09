from django.shortcuts import render
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status, viewsets
from .models import Advertisement
from .serializers import AdvertisementSerializer
from django.db.models import Q
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.permissions import IsAuthenticated

# from django.utils.decorators import method_decorator
# from django.views.decorators.csrf import csrf_exempt
# Create your views here.

def ad_listing(request):
    """HTML view to display all approved advertisements"""
    return render(request, 'demo/ad_listing.html')

def ad_submit(request):
    """HTML view to submit a new advertisement"""
    return render(request, 'demo/ad_submit.html')

def profile_check(request):
    """HTML view to display all approved advertisements"""
    return render(request, 'demo/profile.html')

class HelloViewSet(viewsets.ViewSet):
    def list(self, request):
        return Response({"message": "List called"})
    
    def create(self, request):
        return Response({"message": "Create called"})
    
    def retrieve(self, request, pk=None):
        return Response({"message": f"Retrieve {pk}"})
    
class AdModelViewSet(viewsets.ModelViewSet):
# class AdModelViewSet(viewsets.ReadOnlyModelViewSet):
    # queryset = Advertisement.objects.all().filter(is_approved=True)
    serializer_class = AdvertisementSerializer
    filter_backends = [DjangoFilterBackend]
    filterset_fields = {
        'expected_price':['exact', 'gte', 'lte'],
        'item':['icontains'],
        'description':['icontains']
    }
    
    def get_queryset(self):
        queryset = Advertisement.objects.all().filter(is_approved=True)
        
        # query = self.request.GET.get('q')
        # if query:
        #     queryset = queryset.filter(
        #         Q(item__icontains=query) |
        #         Q(description__icontains=query)                 
        #     )
        return queryset

# @method_decorator(csrf_exempt, name='dispatch')
class AdListView(APIView):
    authentication_classes = []
    permission_classes = []
    
    def get(self, request):
        # ads = Advertisement.objects.filter(is_approved=True).order_by("-id")
        ads = Advertisement.objects.filter(is_approved=True)
        serializer = AdvertisementSerializer(ads,many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)
    
    
    def post(self, request):
        serializer = AdvertisementSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(
                {
                    "message": "Advertisement created successfully. Waiting for admin approval.",
                    "data": serializer.data
                },
                status=status.HTTP_201_CREATED
            )
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

class AdDetailView(APIView):
    def get(self, request, pk):
        """Get specific ad if approved"""
        try:
            ad = Advertisement.objects.get(pk=pk, is_approved=True)
            serializer = AdvertisementSerializer(ad)
            return Response(serializer.data, status=status.HTTP_200_OK)
        except Advertisement.DoesNotExist:
            return Response(
                {"error": "Advertisement not found or not approved yet"},
                status=status.HTTP_404_NOT_FOUND
            )
            
            
class ProfileView(APIView):
    permission_classes = [IsAuthenticated]
    
    def get(self, request):
        user = request.user
        return Response({
            "username": user.username,
            "email": user.email
        })