from django.contrib.auth import authenticate, login, logout  # Đã thêm Authentication
from django.contrib.auth.decorators import login_required  # Đã thêm decorator
from django.http import HttpResponseRedirect  # Đã thêm HttpResponseRedirect
from django.shortcuts import render  # Đã thêm render, redirect
from django.urls import reverse_lazy, reverse  # Đã thêm reverse
from django.views.generic import TemplateView, DetailView, ListView, UpdateView, CreateView, DeleteView

# Import Forms (Đảm bảo các Form này đã được tạo trong first_app/forms.py)
from .forms import UserForm, UserProfileInfoForm, LoginForm
# Import Models (Đảm bảo UserProfileInfo có tồn tại)
from .models import About, Blog, Shop


# ===============================================
# CLASS-BASED VIEWS (GIỮ NGUYÊN)
# ===============================================

class IndexView(TemplateView):
    template_name = "index.html"


class AboutView(ListView):
    template_name = "first_app/about.html"
    model = About
    context_object_name = "abouts"


class AboutDetailView(DetailView):
    template_name = "first_app/about_detail.html"
    model = About
    context_object_name = "about"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["abouts"] = About.objects.all()
        return context


class AboutUpdateView(UpdateView):
    fields = ("image", "name", "position", "description", "content")
    model = About
    success_url = reverse_lazy("about")


class AboutCreateView(CreateView):
    fields = ("image", "name", "position", "description", "content")
    model = About
    success_url = reverse_lazy("about")


class AboutDeleteView(DeleteView):
    model = About
    success_url = reverse_lazy("about")


class BlogView(ListView):
    template_name = "first_app/blog.html"
    model = Blog
    context_object_name = "blogs"


class BlogDetailView(DetailView):
    template_name = "first_app/blog_detail.html"
    model = Blog
    context_object_name = "blog"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["blogs"] = Blog.objects.all()
        return context


class BlogUpdateView(UpdateView):
    fields = ("image", "name", "content")
    model = Blog
    success_url = reverse_lazy("blog")


class BlogCreateView(CreateView):
    fields = ("image", "name", "content")
    model = Blog
    success_url = reverse_lazy("blog")


class BlogDeleteView(DeleteView):
    model = Blog
    success_url = reverse_lazy("blog")


class ShopView(ListView):
    template_name = "first_app/shop.html"
    context_object_name = "shops"
    model = Shop


class ShopDetailView(DetailView):
    model = Shop
    template_name = "first_app/shop_detail.html"
    context_object_name = "shop_detail"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["shops"] = Shop.objects.all()
        return context


class ShopUpdateView(UpdateView):
    fields = ("image", "name", "price", "description")
    model = Shop
    success_url = reverse_lazy("shop")


class ShopCreateView(CreateView):
    fields = ("image", "name", "price", "description")
    model = Shop
    success_url = reverse_lazy("shop")


class ShopDeleteView(DeleteView):
    model = Shop
    success_url = reverse_lazy("shop")


class CartView(TemplateView):
    template_name = "first_app/cart.html"


class CheckoutView(TemplateView):
    template_name = "first_app/checkout.html"


class ContactView(TemplateView):
    template_name = "first_app/contact.html"


class ServicesView(TemplateView):
    template_name = "first_app/services.html"


class ThankyouView(TemplateView):
    template_name = "first_app/thankyou.html"


# ===============================================
# CHỨC NĂNG ĐĂNG KÝ, ĐĂNG NHẬP, ĐĂNG XUẤT (BỔ SUNG)
# ===============================================

# ===============================================
# CHỨC NĂNG ĐĂNG KÝ, ĐĂNG NHẬP, ĐĂNG XUẤT (BỔ SUNG)
# ===============================================

def register(request):
    """
    View xử lý đăng ký người dùng mới.
    """
    registered = False

    if request.method == 'POST':
        user_form = UserForm(data=request.POST)
        # Bổ sung request.FILES để xử lý ảnh
        profile_form = UserProfileInfoForm(data=request.POST, files=request.FILES)

        if user_form.is_valid() and profile_form.is_valid():
            # 1. Lưu User cơ bản
            user = user_form.save(commit=False)
            user.set_password(user_form.cleaned_data['password'])  # Băm (hash) mật khẩu
            user.save()

            # 2. Lưu UserProfileInfo (kết nối với User)
            profile = profile_form.save(commit=False)
            profile.user = user

            # Xử lý ảnh đại diện (picture)
            if 'picture' in request.FILES:
                profile.picture = request.FILES['picture']

            profile.save()
            registered = True

            # === Đã thêm phần chuyển hướng (redirect) tại đây ===
            # Chuyển hướng về trang chủ ('index') sau khi đăng ký thành công
            # Hoặc bạn có thể chuyển hướng về trang đăng nhập: return HttpResponseRedirect(reverse('user_login'))
            return HttpResponseRedirect(reverse('index'))

        else:
            # Nếu form không hợp lệ, hiển thị lỗi
            print(user_form.errors)
            print(profile_form.errors)

    else:
        user_form = UserForm()
        profile_form = UserProfileInfoForm()

    return render(request, 'first_app/registration.html', {
        'user_form': user_form,
        'profile_form': profile_form,
        'registered': registered
    })


def user_login(request):
    """
    View xử lý đăng nhập.
    """
    if request.method == 'POST':
        form = LoginForm(data=request.POST)

        if form.is_valid():
            username = form.cleaned_data['username']
            password = form.cleaned_data['password']

            # Xác thực người dùng
            user = authenticate(request, username=username, password=password)

            if user is not None:
                if user.is_active:
                    login(request, user)
                    return HttpResponseRedirect(reverse('index'))  # Chuyển hướng về trang chủ
                else:
                    return render(request, 'first_app/login.html',
                                  {'form': form, 'error_message': 'Tài khoản chưa được kích hoạt.'})
            else:
                # User is None: Xác thực thất bại
                return render(request, 'first_app/login.html',
                              {'form': form, 'error_message': 'Tên đăng nhập hoặc mật khẩu không đúng.'})

    else:
        form = LoginForm()

    return render(request, 'first_app/login.html', {'form': form})


@login_required
def user_logout(request):
    """
    View xử lý đăng xuất.
    """
    logout(request)
    # Chuyển hướng về trang chủ sau khi đăng xuất
    return HttpResponseRedirect(reverse('index'))
