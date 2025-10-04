from django.db import models
from django.contrib.auth.models import AbstractUser, BaseUserManager, Group, Permission

class UserManager(BaseUserManager):
    def create_user(self, phone_number, email, username, password=None):
        if not phone_number or not email:
            raise ValueError("Users must have a phone number and email")
        email = self.normalize_email(email)
        user = self.model(phone_number=phone_number, email=email, username=username)
        user.set_password(password)
        user.save(using=self._db)
        return user

    def create_superuser(self, phone_number, email, username, password=None):
        user = self.create_user(phone_number, email, username, password)
        user.is_verified = True
        user.is_superuser = True
        user.is_staff = True
        user.save(using=self._db)
        return user

class User(AbstractUser):
    phone_number = models.CharField(max_length=15, unique=True)
    email = models.EmailField(unique=True)

    # Avoid reverse accessor clashes
    groups = models.ManyToManyField(
        Group,
        related_name='custom_user_set',
        blank=True,
        help_text='The groups this user belongs to.',
        verbose_name='groups'
    )

    user_permissions = models.ManyToManyField(
        Permission,
        related_name='custom_user_set',
        blank=True,
        help_text='Specific permissions for this user.',
        verbose_name='user permissions'
    )

    REQUIRED_FIELDS = ['email', 'phone_number']
    USERNAME_FIELD = 'username'  # Or 'email' if you want email-based login

    def __str__(self):
        return self.username

class Profile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    display_name = models.CharField(max_length=150)
    bio = models.TextField(blank=True, null=True)
    video = models.FileField(upload_to="videos/", null=True, blank=True)
    avatar = models.ImageField(upload_to="avatars/", null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
