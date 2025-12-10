from django.contrib import admin
from django.urls import path, include
from django.shortcuts import redirect

def home(request):
    # Root URL-də avtomatik /devices/ səhifəsinə yönləndir
    return redirect("/devices/")

urlpatterns = [
    path('', home, name='home'),  # root URL üçün
    path('admin/', admin.site.urls),
    path('devices/', include('switches.urls')),  # app URL-ləri
]
