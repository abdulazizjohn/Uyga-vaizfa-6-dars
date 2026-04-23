from rest_framework.routers import DefaultRouter, SimpleRouter

from .views import BookViewSet
from django.urls import path, include

router = DefaultRouter()
router.register('books', BookViewSet, basename='books')

urlpatterns = router.urls