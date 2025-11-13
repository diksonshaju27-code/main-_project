from django.contrib import admin
from django.urls import path,include
from search import views
from django.urls import path
from . import views

app_name="search"
urlpatterns = [
    path('admin/', admin.site.urls),
    path('',include('shop.urls')),
    path('',views.SearchView.as_view(),name="search")
]
