from django.shortcuts import render
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from .models import Advertisement
from .serializers import AdvertisementSerializer
# from django.utils.decorators import method_decorator
# from django.views.decorators.csrf import csrf_exempt
# Create your views here.

def ad_listing(request):
    """HTML view to display all approved advertisements"""
    return render(request, 'demo/ad_listing.html')

def ad_submit(request):
    """HTML view to submit a new advertisement"""
    return render(request, 'demo/ad_submit.html')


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