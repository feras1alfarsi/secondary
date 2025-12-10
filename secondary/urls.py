from django.contrib import admin
from django.urls import path, include

# لإظهار ملفات media في وضع التطوير
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('admin/', admin.site.urls),

    # ----------------------------------------
    # 📌 ربط مسارات التطبيقات الجديدة
    # ----------------------------------------
    path('', include('core.urls')),                 # الموقع الأساسي
    path('academics/', include('academics.urls')),  # المواد والصفوف والجداول
    path('students/', include('students.urls')),    # الطلاب والمعلمين
]

# ----------------------------------------
# 📁 دعم عرض ملفات MEDIA أثناء التطوير
# ----------------------------------------
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
