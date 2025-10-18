from django.contrib import admin
from django.urls import path
from django.conf import settings
from django.conf.urls.static import static
from shop import views

urlpatterns = [
    path("admin/", admin.site.urls),
    path("",views.index,name="index"),
    path("<int:id>/",views.details, name="detail"),
    path("checkout/", views.checkout , name="checkout")
]+ static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
