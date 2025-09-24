from pathlib import Path
import os

# Loyihaning asosiy papkasini aniqlash
BASE_DIR = Path(__file__).resolve().parent.parent


# ⚠️ Maxfiy kalit (faqat development uchun)
SECRET_KEY = "django-insecure-@w2mc4cg_3x(yc$q^d7#c#2ipn+48$$3yeubnm%27ejxj_#86t"

# Development rejimida True, productionda False bo‘lishi kerak
DEBUG = os.environ.get('DJANGO_DEBUG', True)

ALLOWED_HOSTS = []


# Django ilovalari ro'yxati
INSTALLED_APPS = [
    "django.contrib.admin",
    "django.contrib.auth",
    "django.contrib.contenttypes",
    "django.contrib.sessions",
    "django.contrib.messages",
    "django.contrib.staticfiles",

    # Sening ilovang
    "main",
]


# Middleware sozlamalari
MIDDLEWARE = [
    "django.middleware.security.SecurityMiddleware",
    "django.contrib.sessions.middleware.SessionMiddleware",
    "django.middleware.common.CommonMiddleware",
    "django.middleware.csrf.CsrfViewMiddleware",
    "django.contrib.auth.middleware.AuthenticationMiddleware",
    "django.contrib.messages.middleware.MessageMiddleware",
    "django.middleware.clickjacking.XFrameOptionsMiddleware",
]


# URL konfiguratsiyasi
ROOT_URLCONF = "ish.urls"


# Shablonlar (templates) sozlamalari
TEMPLATES = [
    {
        "BACKEND": "django.template.backends.django.DjangoTemplates",
        "DIRS": [BASE_DIR / "templates"],  # templates papkasi
        "APP_DIRS": True,
        "OPTIONS": {
            "context_processors": [
                "django.template.context_processors.debug",
                "django.template.context_processors.request",
                "django.contrib.auth.context_processors.auth",
                "django.contrib.messages.context_processors.messages",
            ],
        },
    },
]


# WSGI sozlamasi
WSGI_APPLICATION = "ish.wsgi.application"


# Ma'lumotlar bazasi (SQLite default)
DATABASES = {
    "default": {
        "ENGINE": "django.db.backends.sqlite3",
        "NAME": BASE_DIR / "db.sqlite3",
   }
}


# Parol tekshiruvi
AUTH_PASSWORD_VALIDATORS = [
    {
        "NAME": "django.contrib.auth.password_validation.UserAttributeSimilarityValidator",
    },
    {
        "NAME": "django.contrib.auth.password_validation.MinimumLengthValidator",
    },
    {
        "NAME": "django.contrib.auth.password_validation.CommonPasswordValidator",
    },
    {
        "NAME": "django.contrib.auth.password_validation.NumericPasswordValidator",
    },
]


# Til va vaqt sozlamalari
LANGUAGE_CODE = "en-us"

TIME_ZONE = "UTC"

USE_I18N = True

USE_TZ = True


# Statik fayllar sozlamalari
STATIC_URL = "/static/"
STATICFILES_DIRS = [
    BASE_DIR / "static",
]

# Media fayllar sozlamalari
MEDIA_URL = "/media/"
MEDIA_ROOT = BASE_DIR / "media"


# Default primary key field type
DEFAULT_AUTO_FIELD = "django.db.models.BigAutoField"

EMAIL_BACKEND = 'django.core.mail.backends.smtp.EmailBackend'
EMAIL_HOST = 'smtp.gmail.com'
EMAIL_PORT = 587
EMAIL_USE_TLS = True
# EMAIL_USE_SSL = False
EMAIL_HOST_USER = 'tolegenovaduvakil@gmail.com'
EMAIL_HOST_PASSWORD = 'onsyhbxuztouaznu'
DEFAULT_FROM_EMAIL = EMAIL_HOST_USER