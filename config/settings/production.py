from .base import *

DEBUG = False
ALLOWED_HOSTS = ['seaterra-client-portal.azurewebsites.net']
CSRF_TRUSTED_ORIGINS = ['https://seaterra-client-portal.azurewebsites.net']
CORS_ALLOWED_ORIGINS = ["https://seaterra-client-portal.azurewebsites.net"]
STATICFILES_STORAGE = 'whitenoise.storage.CompressedManifestStaticFilesStorage'