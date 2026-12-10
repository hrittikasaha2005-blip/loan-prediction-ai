from django import forms
from django.contrib.auth.forms import PasswordResetForm
from django.contrib.auth.models import User


class UsernamePasswordResetForm(PasswordResetForm):

    email = forms.CharField(
        label="Username",
        max_length=150,
        widget=forms.TextInput(attrs={
            'placeholder': 'Enter your username',
            'required': True
        })
    )

    def get_users(self, username):
        try:
            user = User.objects.get(
                username=username,
                is_active=True
            )

            if user.has_usable_password():
                yield user

        except User.DoesNotExist:
            return


# Profile - personal details
class ProfileDetailsForm(forms.ModelForm):

    class Meta:
        model = User
        fields = ['first_name', 'email']
        labels = {
            'first_name': 'Full name',
            'email': 'Email address',
        }
        widgets = {
            'first_name': forms.TextInput(attrs={'placeholder': 'Your full name', 'autocomplete': 'name'}),
            'email': forms.EmailInput(attrs={'placeholder': 'you@example.com', 'autocomplete': 'email'}),
        }


# Profile - picture upload
class AvatarForm(forms.Form):

    MAX_SIZE = 2 * 1024 * 1024  # 2 MB

    avatar = forms.ImageField(
        label="Profile picture",
        widget=forms.ClearableFileInput(attrs={'accept': 'image/png, image/jpeg, image/webp, image/gif'})
    )

    def clean_avatar(self):
        avatar = self.cleaned_data['avatar']
        if avatar.size > self.MAX_SIZE:
            raise forms.ValidationError("Please choose an image smaller than 2 MB.")
        return avatar