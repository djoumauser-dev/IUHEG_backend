
from django.contrib import admin
from django.urls import path, include
from drf_spectacular.views import SpectacularAPIView, SpectacularRedocView, SpectacularSwaggerView

urlpatterns = [
    path('admin/', admin.site.urls),
    path("api/", include("api.urls") ),
    path("account/", include("account.urls")),
    
    # 1. La route qui génère le schéma (le nom 'schema' est CRUCIAL ici)
    path('api/schema/', SpectacularAPIView.as_view(), name='schema'),

    # 2. L'interface Swagger qui appelle le nom 'schema' ci-dessus
    path('api/docs/', SpectacularSwaggerView.as_view(url_name='schema'), name='swagger-ui'),
]
