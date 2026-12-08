from django.urls import path, include
from . import views
from rest_framework.routers import DefaultRouter
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView
from drf_spectacular.views import SpectacularSwaggerView, SpectacularAPIView

router = DefaultRouter()
router.register('category', views.CategoryView, basename='category')
router.register('products', views.ProductView, basename='products')
router.register('orders', views.OrderView, basename='orders')


urlpatterns = [
    path('api/summary/', views.OrderSummaryView.as_view(), name='summary'),
    path('api/', include(router.urls)),
    path('api/schema/', SpectacularAPIView.as_view(), name='schema'),
    path('api/docs/', SpectacularSwaggerView.as_view(url_name='schema'), name='swagger-ui'),
    path('api/token/', TokenObtainPairView.as_view(), name='auth_token'),
    path('api/token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
    path('api-auth/', include('rest_framework.urls')),
    path('api/register/', views.RegisterView.as_view(), name='register'),
]