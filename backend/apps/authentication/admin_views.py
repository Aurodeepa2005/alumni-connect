from rest_framework import status
from rest_framework.decorators import api_view, permission_classes
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from django.core.mail import send_mail
from django.conf import settings
from apps.users.models import User
from apps.users.serializers import UserSerializer


def is_admin(user):
    """Check if user is admin"""
    return user.is_authenticated and user.role == 'admin'


@api_view(['GET'])
@permission_classes([IsAuthenticated])
def get_pending_alumni(request):
    """Get list of alumni pending verification - Admin only"""
    if not is_admin(request.user):
        return Response({
            'error': 'Only admins can access this endpoint'
        }, status=status.HTTP_403_FORBIDDEN)
    
    pending_alumni = User.objects.filter(role='alumni', is_verified=False, is_active=False)
    serializer = UserSerializer(pending_alumni, many=True)
    return Response(serializer.data, status=status.HTTP_200_OK)


@api_view(['POST'])
@permission_classes([IsAuthenticated])
def verify_alumni(request, user_id):
    """Verify alumni account - Admin only"""
    if not is_admin(request.user):
        return Response({
            'error': 'Only admins can verify alumni'
        }, status=status.HTTP_403_FORBIDDEN)
    
    try:
        alumni = User.objects.get(id=user_id, role='alumni')
    except User.DoesNotExist:
        return Response({
            'error': 'Alumni user not found'
        }, status=status.HTTP_404_NOT_FOUND)
    
    # Verify and activate alumni account
    alumni.is_verified = True
    alumni.is_active = True
    alumni.save()
    
    # Send verification email
    try:
        send_mail(
            subject='Alumni Connect - Account Verified',
            message=f'Hello {alumni.first_name},\n\n'
                    f'Your Alumni Connect account has been verified by the admin.\n'
                    f'You can now login to Alumni Connect using your email and password.\n\n'
                    f'Welcome to the Alumni Connect community!\n\n'
                    f'Best regards,\nAlumni Connect Team',
            from_email=settings.DEFAULT_FROM_EMAIL,
            recipient_list=[alumni.email],
            fail_silently=True,
        )
    except Exception as e:
        print(f"Failed to send email: {e}")
    
    return Response({
        'message': f'Alumni {alumni.email} verified successfully',
        'user': UserSerializer(alumni).data
    }, status=status.HTTP_200_OK)


@api_view(['POST'])
@permission_classes([IsAuthenticated])
def reject_alumni(request, user_id):
    """Reject alumni account - Admin only"""
    if not is_admin(request.user):
        return Response({
            'error': 'Only admins can reject alumni'
        }, status=status.HTTP_403_FORBIDDEN)
    
    try:
        alumni = User.objects.get(id=user_id, role='alumni')
    except User.DoesNotExist:
        return Response({
            'error': 'Alumni user not found'
        }, status=status.HTTP_404_NOT_FOUND)
    
    # Send rejection email
    try:
        send_mail(
            subject='Alumni Connect - Account Application',
            message=f'Hello {alumni.first_name},\n\n'
                    f'Thank you for your interest in Alumni Connect.\n'
                    f'Unfortunately, we were unable to verify your alumni status at this time.\n\n'
                    f'If you believe this is an error, please contact support.\n\n'
                    f'Best regards,\nAlumni Connect Team',
            from_email=settings.DEFAULT_FROM_EMAIL,
            recipient_list=[alumni.email],
            fail_silently=True,
        )
    except Exception as e:
        print(f"Failed to send email: {e}")
    
    # Delete the user account
    alumni.delete()
    
    return Response({
        'message': 'Alumni application rejected'
    }, status=status.HTTP_200_OK)


@api_view(['GET'])
@permission_classes([IsAuthenticated])
def get_all_users(request):
    """Get all users - Admin only"""
    if not is_admin(request.user):
        return Response({
            'error': 'Only admins can access this endpoint'
        }, status=status.HTTP_403_FORBIDDEN)
    
    users = User.objects.all()
    serializer = UserSerializer(users, many=True)
    return Response(serializer.data, status=status.HTTP_200_OK)
