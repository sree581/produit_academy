from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from .models import Resource

@login_required
def resources_list(request):
    user_profile = request.user.userprofile
    
    # Get all resources for the user's subscription level
    resources = Resource.objects.filter(subscription_level__in=[user_profile.subscription_level, 'free'])
    
    context = {
        'resources': resources,
        'subscription_level': user_profile.subscription_level
    }
    return render(request, 'resources/resources_list.html', context)
