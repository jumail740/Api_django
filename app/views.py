from django.shortcuts import render
from django.http import JsonResponse,HttpResponse
from .models import *
from .serializers import *
from django.views.decorators.csrf import csrf_exempt
from rest_framework.parsers import JSONParser
# Create your views here.

# def fun(request):
#     return JsonResponse({'Name':'Jumail','Age':21,'Address':'Kerala','Email':'jumail@gmail.com'})

# def fun(request):
#     if request.method=='GET':
#         d=Students.objects.all()
#         s=studentSerializers(d,many=True)
#     return JsonResponse(s.data,safe=False)


# @csrf_exempt
# def fun(request):
    
#     if request.method=='GET':
#         d=Students.objects.all()
#         s=studentModelSerializer(d,many=True)
#         return JsonResponse(s.data,safe=False)
    
#     elif request.method=='POST':
#         d=JSONParser().parse(request)
#         s= studentModelSerializer(data=d)
#         if s.is_valid():
#             s.save()
#             return JsonResponse(s.data)
#         else:
#             return JsonResponse(s.errors)
            
    
@csrf_exempt
def fun(request,d):
    try:
        demo=Students.objects.get(pk=d)
    except:
        return HttpResponse('Students not found!!')
    if request.method=='GET':
        s=studentModelSerializer(demo)
        return JsonResponse(s.data,safe=False)
    elif request.method=='PUT':
        d=JSONParser().parse(request)
        s=studentModelSerializer(demo,data=d)
        if s.is_valid():
            s.save()
            return JsonResponse(s.data)
        else:
            return JsonResponse(s.errors)
    elif request.method== 'DELETE':
        demo.delete()
        return HttpResponse('Deleted!!!!')