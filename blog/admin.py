from django.contrib import admin

from blog.models import Home, Home1, Home2, Home3, Home5, Home4


# Register your models here.
@admin.register(Home)
class HomeAdmin(admin.ModelAdmin):
    list_display = ['nomi']


@admin.register(Home1)
class Home1Admin(admin.ModelAdmin):
    list_display = ['nomi']


@admin.register(Home2)
class Home2Admin(admin.ModelAdmin):
    list_display = ['nomi']



@admin.register(Home3)
class Home3Admin(admin.ModelAdmin):
    list_display = ['nomi']



@admin.register(Home4)
class Home4Admin(admin.ModelAdmin):
    list_display = ['nomi']



@admin.register(Home5)
class Home5Admin(admin.ModelAdmin):
    list_display = ['nomi']