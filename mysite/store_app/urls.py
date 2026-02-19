from .views import *
from rest_framework import routers
from django.urls import path, include

router = routers.SimpleRouter()
router.register(r'following', FollowingViewSet, basename='following_list')
router.register(r'hashtag', HashTagViewSet, basename='hashtag_list')
router.register(r'archive', ArchiveViewSet, basename='archive_list')
router.register(r'archive_items', ArchiveItemsViewSet, basename='archive_items_list')

urlpatterns = [
    path('', include(router.urls)),
    path('user/me/', UsersProfileListAPIView.as_view(), name='user_list' ),
    path('user/me/<int:pk>/', UserProfileEditAPIView.as_view(), name='user_edit' ),
    path('user/', UserProfileSimpleAPIView.as_view(), name='user_list'),
    path('user/<int:pk>/', UsersDetailAPIView.as_view(), name='user_detail'),

    path('post/', PostListAPIView.as_view(), name='post_list' ),
    path('post/<int:pk>/', PostDetailAPIView.as_view(), name='post_detail' ),
    path('post/create/', PostCreateAPIView.as_view(), name='post_list' ),
    path( 'post_content/create/', PostContentCreateAPIView.as_view(), name='post_content_list' ),\
    path( 'post_like/create/', PostLikeCreateAPIView.as_view(), name='post_like_list'),

    path( 'review/create/', ReviewCreateAPIView.as_view(), name='following_list' ),
    path( 'review_like/create/', ReviewLikeCreateAPIView.as_view(), name='following_list' ),

    path( 'nots/', NotsListAPIView.as_view(), name='following_list' ),
    path( 'nots/create/', NotsCreateAPIView.as_view(), name='following_list' ),

    path( 'stories/', StoriesListAPIView.as_view(), name='following_list' ),
    path( 'stories/<int:pk>/', StoriesDetailAPIView.as_view(), name='following_list' ),
    path( 'stories/create/', StoriesCreateAPIView.as_view(), name='following_list' ),

    path('register/', RegisterView.as_view(), name='register'),
    path('login/', LoginView.as_view(), name='login'),
    path('logout/', LogoutView.as_view(), name='logout'),

]