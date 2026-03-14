from django.shortcuts import render
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status

from .models import Certification
from .serializers import CertificationSerializer


class CertificationListCreateAPIView(APIView):
    def get(self, request):
    
       course_id = request.GET.get('course_id')

       if course_id:
        certifications = Certification.objects.filter(
            coursecertificationmapping__course_id=course_id
        )
       else:
          certifications = Certification.objects.all()

       serializer = CertificationSerializer(certifications, many=True)
       return Response(serializer.data)
    
    def post(self, request):
        serializer = CertificationSerializer(data=request.data)

        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)

        return Response(serializer.errors)


class CertificationDetailAPIView(APIView):

    def get_object(self, id):
        try:
            return Certification.objects.get(id=id)
        except Certification.DoesNotExist:
            return None

    def get(self, request, id):
        certification = self.get_object(id)

        if not certification:
            return Response({"error": "Certification not found"}, status=404)

        serializer = CertificationSerializer(certification)
        return Response(serializer.data)

    def put(self, request, id):
        certification = self.get_object(id)
        serializer = CertificationSerializer(certification, data=request.data)

        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)

        return Response(serializer.errors)

    def patch(self, request, id):
        certification = self.get_object(id)
        serializer = CertificationSerializer(certification, data=request.data, partial=True)

        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)

        return Response(serializer.errors)

    def delete(self, request, id):
        certification = self.get_object(id)
        certification.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)