import os
from .settings import *

# Отключаем DEBUG для продакшена
DEBUG = False

# Разрешаем только Amvera
ALLOWED_HOSTS = [
    'ural-product-site.amvera.io',
    'ural-product.amvera.io',
    'ваш-логин.amvera.io',
    'localhost',
    '127.0.0.1',
]

# Настройки статики
STATIC_ROOT = os.path.join(BASE_DIR, 'static')
STATIC_URL = '/static/'

# Настройки медиа
MEDIA_ROOT = os.path.join(BASE_DIR, 'media')
MEDIA_URL = '/media/'

# Безопасность
SECURE_SSL_REDIRECT = True
SESSION_COOKIE_SECURE = True
CSRF_COOKIE_SECURE = True
SECURE_BROWSER_XSS_FILTER = True
SECURE_CONTENT_TYPE_NOSNIFF = True

# Для SQLite (на Amvera работает)
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.sqlite3',
        'NAME': os.path.join(BASE_DIR, 'db.sqlite3'),
    }
}

# Если нужна PostgreSQL (лучше для продакшена)
# DATABASES = {
#     'default': {
#         'ENGINE': 'django.db.backends.postgresql',
#         'NAME': os.environ.get('DB_NAME', 'ural_product'),
#         'USER': os.environ.get('DB_USER', 'ural_user'),
#         'PASSWORD': os.environ.get('DB_PASSWORD', ''),
#         'HOST': os.environ.get('DB_HOST', 'localhost'),
#         'PORT': os.environ.get('DB_PORT', '5432'),
#     }
# }
# WhiteNoise для статики
MIDDLEWARE = [
    'django.middleware.security.SecurityMiddleware',
    'whitenoise.middleware.WhiteNoiseMiddleware',  # ДОБАВИТЬ
    'django.contrib.sessions.middleware.SessionMiddleware',
    # ... остальные
]

STATICFILES_STORAGE = 'whitenoise.storage.CompressedManifestStaticFilesStorage'