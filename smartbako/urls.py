"""URL utama aplikasi SmartBako."""

from django.contrib.auth import views as auth_views
from django.urls import path, reverse_lazy

from . import views

# Mengambil daftar URL dari file lain.
from .urls_admin import urlpatterns as admin_urls
from .urls_pengguna import urlpatterns as pengguna_urls


# Namespace untuk semua URL aplikasi SmartBako.
app_name = "smartbako"


urlpatterns = [
    # ==============================
    # HALAMAN PUBLIK
    # ==============================

    path("", views.landing_page, name="landing_page"),
    path("fitur/", views.fitur_publik, name="fitur"),
    path("produk-publik/", views.katalog_publik, name="produk_publik"),
    path("tentang-kami/", views.tentang_kami, name="tentang_kami"),

    # ==============================
    # LOGIN DAN REGISTRASI
    # ==============================

    path("masuk/", views.login_pengguna, name="login"),
    path("daftar/", views.registrasi_pengguna, name="registrasi"),
    path("keluar/", views.logout_pengguna, name="logout"),

    # ==============================
    # LUPA KATA SANDI
    # (memakai fitur bawaan Django, hanya template-nya yang dibuat sendiri)
    # ==============================

    # 1. Pengguna mengisi email.
    path(
        "lupa-password/",
        auth_views.PasswordResetView.as_view(
            template_name="smartbako/auth/lupa_password.html",
            email_template_name="smartbako/auth/email/reset_password_email.txt",
            subject_template_name="smartbako/auth/email/reset_password_subjek.txt",
            success_url=reverse_lazy("smartbako:lupa_password_terkirim"),
        ),
        name="lupa_password",
    ),

    # 2. Pemberitahuan bahwa email sudah dikirim.
    path(
        "lupa-password/terkirim/",
        auth_views.PasswordResetDoneView.as_view(
            template_name="smartbako/auth/lupa_password_terkirim.html",
        ),
        name="lupa_password_terkirim",
    ),

    # 3. Link dari email: pengguna membuat kata sandi baru.
    path(
        "reset-password/<uidb64>/<token>/",
        auth_views.PasswordResetConfirmView.as_view(
            template_name="smartbako/auth/reset_password.html",
            success_url=reverse_lazy("smartbako:reset_password_selesai"),
        ),
        name="reset_password",
    ),

    # 4. Kata sandi berhasil diganti.
    path(
        "reset-password/selesai/",
        auth_views.PasswordResetCompleteView.as_view(
            template_name="smartbako/auth/reset_password_selesai.html",
        ),
        name="reset_password_selesai",
    ),
]

# Menggabungkan URL pengguna dan admin ke URL utama.
urlpatterns += pengguna_urls
urlpatterns += admin_urls