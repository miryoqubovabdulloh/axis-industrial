from django.contrib import admin
from django.urls import path
from axis.views import axis,landing_pages,the_pages

urlpatterns = [
    path('',axis, name='index'),
    path('landing-pages/',landing_pages, name='landing_pages'),
    path('the-observer/',the_pages, name='the_pages'),
    path('admin/', admin.site.urls),
]
