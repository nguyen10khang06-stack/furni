from django.contrib import admin

from first_app.models import Product, Shop, About, Blog, UserProfileInfo

# Register your models here.
admin.site.register(Product)
admin.site.register(Shop)
admin.site.register(About)
admin.site.register(Blog)
admin.site.register(UserProfileInfo)
