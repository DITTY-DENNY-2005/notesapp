from django.contrib import admin
from django.urls import path, include
from notes import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.landing_page, name='landing'),
    path('notes/', include('notes.urls')),
    path('login/', views.login_view, name='login'),
    path('register/', views.register_view, name='register'),
    path('logout/', views.logout_view, name='logout'),
    path("view/<int:note_id>/", views.view_note, name="view_note"),

]
