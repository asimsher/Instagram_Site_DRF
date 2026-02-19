from django.db import models
from django.contrib.auth.models import AbstractUser
from django.core.validators import MinValueValidator, MaxValueValidator
from phonenumber_field.modelfields import PhoneNumberField
from rest_framework.exceptions import ValidationError


class UserProfile(AbstractUser):
    age = models.PositiveSmallIntegerField(validators=[MinValueValidator(16),
                                                       MaxValueValidator(90)], null=True, blank=True)
    phone_number = PhoneNumberField(null=True, blank=True)
    user_photo = models.ImageField(upload_to='user_photo/',null=True, blank=True)
    user_link = models.TextField(null=True, blank=True)
    bio = models.CharField(max_length=250, null=True, blank=True)
    is_official = models.BooleanField(default=False)
    close_account = models.BooleanField(default=False)
    date_registered = models.DateField(auto_now_add=True)


    def get_count_following(self):
        people = self.user_following.all()
        if people.exists():
            return people.count()
        return 0

    def get_count_follower(self):
        people = self.user_follower.all()
        if people.exists():
            return people.count()
        return 0

    def get_count_post(self):
        posts = self.post_author.all()
        if posts.exists():
            return posts.count()
        return 0

    def __str__(self):
        return f'{self.first_name}, {self.last_name}, {self.username}'


class Following(models.Model):
    following = models.ForeignKey(UserProfile, on_delete=models.CASCADE, related_name='user_following')
    follower = models.ForeignKey(UserProfile, on_delete=models.CASCADE, related_name='user_follower')
    created_date = models.DateField()

    def clean(self):
        super().clean()
        if not self.follower and not self.following:
            raise ValidationError('Выберите как минимум один из вариантов (подписчик, подписавшийся)!')
        if self.follower == self.following:
            raise ValidationError('Ты не можешь следовать за самим собой!')

    class Meta:
        unique_together = ('follower', 'following')

    def __str__(self):
        return f'{self.follower}, {self.following}'


class HashTag(models.Model):
    hashtag_name = models.CharField(max_length=100, unique=True)

    def __str__(self):
        return self.hashtag_name


class Post( models.Model ):
    author = models.ForeignKey(UserProfile, on_delete=models.CASCADE, related_name='post_author')
    hashtag = models.ManyToManyField(HashTag, blank=True, related_name='hashtag_post')
    description = models.TextField(null=True, blank=True)
    created_date = models.DateTimeField(auto_now_add=True)
    people = models.ManyToManyField(UserProfile,blank=True, related_name='tagged_in_posts')

    def get_count_post_like(self):
        likes = self.post_like.all()
        if likes.exists():
            return likes.count()
        return 0

    def get_count_comments(self):
        comments = self.post_review.all()
        if comments.exists():
            return comments.count()
        return 0

    def __str__(self):
        return f'Post by {self.author} at {self.created_date}'



class PostContent(models.Model):
    post = models.ForeignKey(Post, on_delete=models.CASCADE,  related_name='post_content')
    content = models.FileField(upload_to='post_content/')
    created_date = models.DateTimeField(auto_now_add=True)


    def __str__(self):
        return f'Content for {self.post}'


class PostLike(models.Model):
    user = models.ForeignKey( UserProfile, on_delete=models.CASCADE, related_name='postlike_user')
    post = models.ForeignKey(Post, on_delete=models.CASCADE, related_name='post_like')
    like = models.BooleanField(default=False)
    created_date = models.DateTimeField(auto_now_add=True)


    class Meta:
        unique_together = ('user', 'post')

    def __str__(self):
        return f'{self.user} liked {self.post}'

class Review(models.Model):
    post = models.ForeignKey(Post, on_delete=models.CASCADE, related_name='post_review')
    user = models.ForeignKey(UserProfile, on_delete=models.CASCADE, related_name='review_user')
    comment = models.TextField(null=True, blank=True)
    parent = models.ForeignKey('self', null=True, blank=True, on_delete=models.CASCADE,  related_name='replies')
    created_date = models.DateField(auto_now_add=True)


    def get_count_review_like(self):
        likes = self.review_like.all()
        if likes.exists():
            return likes.count()
        return 0

    def __str__(self):
        return f'Review by {self.user} on {self.post}'


class ReviewLike( models.Model ):
    user = models.ForeignKey(UserProfile, on_delete=models.CASCADE, related_name='review_like_user')
    review = models.ForeignKey(Review, on_delete=models.CASCADE, related_name='review_like')
    like = models.BooleanField(default=False)
    created_date = models.DateTimeField()

    class Meta:
        unique_together = ('user', 'review')

    def __str__(self):
        return f'{self.user} liked review'


class Nots(models.Model):
    user = models.OneToOneField(UserProfile, on_delete=models.CASCADE, related_name='user_nots')
    music = models.FileField(null=True, blank=True)
    description = models.TextField(null=True, blank=True)
    created_date = models.DateTimeField()

    def __str__(self):
        return f'Nots by {self.user}'


class Stories(models.Model):
    user = models.ForeignKey(UserProfile, on_delete=models.CASCADE, related_name='user_stories')
    content = models.FileField()
    is_active = models.BooleanField(default=True)
    created_date = models.DateTimeField()

    def __str__(self):
        return f'Story by {self.user}'


class Archive(models.Model):
    user = models.OneToOneField(UserProfile, on_delete=models.CASCADE, related_name='user_archive')
    created_date = models.DateTimeField()

    def __str__(self):
        return f'Archive of {self.user}'


class ArchiveItems(models.Model):
    archive = models.ForeignKey(Archive, on_delete=models.CASCADE, related_name='archive_items')
    stories = models.ForeignKey(Stories, on_delete=models.CASCADE)
    created_date = models.DateTimeField()

    def __str__(self):
        return f'Archived story in {self.archive}'