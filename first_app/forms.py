from django import forms
from django.contrib.auth.forms import AuthenticationForm  # Dùng cho LoginForm
from django.contrib.auth.models import User

# Import UserProfileInfo model bạn vừa tạo/cập nhật
from .models import UserProfileInfo


# ===============================================
# 1. FORM ĐĂNG KÝ USER CƠ BẢN (Django User Model)
# ===============================================
class UserForm(forms.ModelForm):
    # Thêm trường mật khẩu, sử dụng widget PasswordInput để ẩn input
    password = forms.CharField(widget=forms.PasswordInput())
    # Thêm trường nhập lại mật khẩu để xác nhận
    password2 = forms.CharField(widget=forms.PasswordInput(), label="Confirm Password")

    class Meta:
        model = User
        # Chỉ lấy các trường cơ bản cho việc đăng ký
        fields = ('username', 'email', 'password')

    def clean(self):
        """Kiểm tra xem hai mật khẩu nhập vào có khớp nhau không."""
        cleaned_data = super().clean()
        password = cleaned_data.get('password')
        password2 = cleaned_data.get('password2')

        if password and password2 and password != password2:
            raise forms.ValidationError(
                "Mật khẩu nhập lại không khớp."
            )
        return cleaned_data


# ===============================================
# 2. FORM ĐĂNG KÝ THÔNG TIN MỞ RỘNG (UserProfileInfo Model)
# ===============================================
class UserProfileInfoForm(forms.ModelForm):
    class Meta:
        model = UserProfileInfo
        # Không bao gồm trường 'user' vì nó được điền tự động trong view
        fields = ('portfolio', 'picture')


# ===============================================
# 3. FORM ĐĂNG NHẬP (Sử dụng AuthenticationForm có sẵn)
# ===============================================
class LoginForm(AuthenticationForm):
    # Kế thừa từ AuthenticationForm, chỉ cần tùy chỉnh widget để đẹp hơn
    username = forms.CharField(
        label='Tên đăng nhập',
        widget=forms.TextInput(attrs={'class': 'form-control'})
    )
    password = forms.CharField(
        label='Mật khẩu',
        widget=forms.PasswordInput(attrs={'class': 'form-control'})
    )
