from django.db import models
from django.core.validators import RegexValidator

username_validator = RegexValidator(
    regex=r'^(?!\d+$)[A-Za-z0-9_]+$',
    message='Username cannot be only numbers.'
)

class CustomUser(models.Model):
    username = models.CharField(
        max_length=100,
        validators=[username_validator],
        unique=True
    )
    email = models.EmailField(unique=True)
    password = models.CharField(max_length=300)

    # def __str__(self):
    #     return self.username

    # def set_password(self, raw_password):
    #     self.password = make_password(raw_password)

    # def check_password(self, raw_password):
    #     return check_password(raw_password, self.password)

class adminLogin(models.Model):
    username=models.CharField(max_length=50)
    password=models.CharField(max_length=100)

