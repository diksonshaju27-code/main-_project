from django.contrib import admin
from django.urls import path
from django.conf.urls.static import static
from django.conf import settings
from shop import views

app_name="shop"
urlpatterns = [
    path('admin/', admin.site.urls),
    path('',views.Categoryview.as_view(),name='categories'),
    path('products/<int:i>',views.ProductView.as_view(),name='product'),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL,document_root=settings.MEDIA_ROOT)
