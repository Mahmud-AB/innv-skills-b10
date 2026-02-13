from user.models import User
from django.http import JsonResponse

def duplicate_check(request):
    print(request.GET)
    email = request.GET.get('email')
    print(email)
    user_obj = User.objects.filter(email=email)
    print(user_obj)
    if user_obj.exists():
        return JsonResponse({"message":"Already Exist","status":400})
    return JsonResponse({"message":"OK","status":200})

