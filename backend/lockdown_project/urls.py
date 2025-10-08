from django.contrib import admin
from django.urls import path, include
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView

urlpatterns = [
    path('admin/', admin.site.urls),

    # JWT authentication endpoints
    path('api/token/', TokenObtainPairView.as_view(), name='token_obtain_pair'),
    path('api/token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),

    # Users app endpoints
    path('api/', include('users.urls')),

    # Proposals app endpoints
    path('api/proposals/', include('proposals.urls')),

    # Projects app endpoints
    path('api/projects/', include('projects.urls')),

]
