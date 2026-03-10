from rest_framework.routers import DefaultRouter

from .views import AuthorViewSet, BookViewSet

router = DefaultRouter()

router.register('authors', AuthorViewSet,basename='author')
router.register('books', BookViewSet)

urlpatterns = router.urls
