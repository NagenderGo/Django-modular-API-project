from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from .models import Vendor
from .serializers import VendorSerializer
from drf_yasg.utils import swagger_auto_schema

class VendorListCreateAPIView(APIView):

    def get(self, request):
        vendors = Vendor.objects.all()
        serializer = VendorSerializer(vendors, many=True)
        return Response(serializer.data)

    @swagger_auto_schema(request_body=VendorSerializer)
    def post(self, request):
        serializer = VendorSerializer(data=request.data)
        if serializer.is_valid():
           serializer.save()
           return Response(serializer.data, status=201)
        return Response(serializer.errors, status=400)

class VendorDetailAPIView(APIView):

    def get_object(self, id):
        try:
            return Vendor.objects.get(id=id)
        except Vendor.DoesNotExist:
            return None

    def get(self, request, id):
        vendor = self.get_object(id)

        if not vendor:
            return Response({"error": "Vendor not found"}, status=404)

        serializer = VendorSerializer(vendor)
        return Response(serializer.data)

    def put(self, request, id):
        vendor = self.get_object(id)
        serializer = VendorSerializer(vendor, data=request.data)

        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)

        return Response(serializer.errors)

    def patch(self, request, id):
        vendor = self.get_object(id)
        serializer = VendorSerializer(vendor, data=request.data, partial=True)

        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)

        return Response(serializer.errors)

    def delete(self, request, id):
        vendor = self.get_object(id)
        vendor.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)