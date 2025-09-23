from rest_framework import routers
from libros.views import BookViewSet

router = routers.DefaultRouter()
router.register(r'books', BookViewSet)