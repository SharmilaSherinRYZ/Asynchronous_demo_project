from django.shortcuts import render
import asyncio
from django.http import JsonResponse
from django.views import View

class DelayView(View):
    async def get(self,request):
        try:
            time=float(request.GET.get('time',0))
            await asyncio.sleep(time)
            return JsonResponse({'status':'done','slept':time},status=200)
        except Exception as e:
            return JsonResponse({'error':str(e)},status=400)