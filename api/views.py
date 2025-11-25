# api/views.py
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from django.http import FileResponse
from django.conf import settings
import os
from .models import ContactMessage
from .serializers import ContactMessageSerializer

@api_view(['POST'])
def contact_form(request):
    """Handle contact form submissions"""
    serializer = ContactMessageSerializer(data=request.data)
    
    if serializer.is_valid():
        serializer.save()
        
        # TODO: Send email notification here
        # send_mail(
        #     subject=f"New Contact: {serializer.validated_data['subject']}",
        #     message=serializer.validated_data['message'],
        #     from_email=settings.DEFAULT_FROM_EMAIL,
        #     recipient_list=[settings.ADMIN_EMAIL],
        # )
        
        return Response(
            {'message': 'Message sent successfully! I\'ll get back to you soon.'},
            status=status.HTTP_201_CREATED
        )
    
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


@api_view(['GET'])
def download_resume(request):
    """Serve resume PDF file"""
    resume_path = os.path.join(settings.BASE_DIR, 'static', 'resume.pdf')
    
    if os.path.exists(resume_path):
        return FileResponse(
            open(resume_path, 'rb'),
            content_type='application/pdf',
            as_attachment=True,
            filename='Ramesh_Kanna_Resume.pdf'
        )
    
    return Response(
        {'error': 'Resume not found'},
        status=status.HTTP_404_NOT_FOUND
    )