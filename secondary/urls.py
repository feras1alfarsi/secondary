from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),

    # ----------------------------------------
    # 📌 ربط مسارات التطبيقات الجديدة
    # ----------------------------------------
    path('', include('core.urls')),             # الموقع الأساسي
    path('academics/', include('academics.urls')),  # المواد والصفوف والجداول
    path('students/', include('students.urls')),    # الطلاب والمعلمين
]
