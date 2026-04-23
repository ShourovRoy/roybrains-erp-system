from dotenv import load_dotenv
from pathlib import Path
import os

load_dotenv()

DB_URL=os.getenv("DB_URL")
DB_USER=os.getenv("DB_USER")
DB_PASS=os.getenv("DB_PASS")
DB_NAME=os.getenv("DB_NAME")
DB_PORT=os.getenv("DB_PORT")


# Build paths inside the project like this: BASE_DIR / 'subdir'.
BASE_DIR = Path(__file__).resolve().parent.parent


# Quick-start development settings - unsuitable for production
# See https://docs.djangoproject.com/en/5.1/howto/deployment/checklist/

# SECURITY WARNING: keep the secret key used in production secret!
SECRET_KEY = os.getenv("APP_SECRET")

# SECURITY WARNING: don't run with debug turned on in production!
DEBUG = os.environ.get("ENVIRONMENT") == "DEVELOPMENT"

# Add allowed hosts in the list eg: example.com
ALLOWED_HOSTS = os.environ.get("ALLOWED_HOSTS", "").split(",")

# Add your trusted origin in the list eg: https://example.com
CSRF_TRUSTED_ORIGINS = os.environ.get("CSRF_TRUSTED_ORIGINS", "").split(",")

# Application definition

INSTALLED_APPS = [
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',
    'utils',
    'inventory',
    'business',
    'purchase_record',
    'delivery_order',
    'ledger',
    'finance_flow',
    'internal_banking',
    'cashbook',
    'capital_management',
    'expense_record',
    'journal',
    'storages',
]

MIDDLEWARE = [
    'django.middleware.security.SecurityMiddleware',
    'django.contrib.sessions.middleware.SessionMiddleware',
    'django.middleware.common.CommonMiddleware',
    'django.middleware.csrf.CsrfViewMiddleware',
    'django.contrib.auth.middleware.AuthenticationMiddleware',
    'django.contrib.messages.middleware.MessageMiddleware',
    'django.middleware.clickjacking.XFrameOptionsMiddleware',
    # 'whitenoise.middleware.WhiteNoiseMiddleware',
]

ROOT_URLCONF = 'core.urls'

TEMPLATES = [
    {
        'BACKEND': 'django.template.backends.django.DjangoTemplates',
        'DIRS': ['templates'],
        'APP_DIRS': True,
        'OPTIONS': {
            'context_processors': [
                'django.template.context_processors.debug',
                'django.template.context_processors.request',
                'django.contrib.auth.context_processors.auth',
                'django.contrib.messages.context_processors.messages',
            ],
        },
    },
]

WSGI_APPLICATION = 'core.wsgi.application'


# Database
# https://docs.djangoproject.com/en/5.1/ref/settings/#databases
if DEBUG:
    print("++++++++ debugging database on ++++++++++")
    DATABASES = {
        'default': {
            'ENGINE': 'django.db.backends.postgresql',
            'NAME': DB_NAME,
            'USER': DB_USER,
            'PASSWORD': DB_PASS,
            'HOST': DB_URL,
            'PORT': DB_PORT,
            'OPTIONS': {
                'sslmode': 'require' if os.environ.get("DB_TYPE") == "REMOTE" else None,
            },
        }
    }
else:
    DATABASES = {
        'default': {
            'ENGINE': 'django.db.backends.postgresql',
            'NAME': DB_NAME,
            'USER': DB_USER,
            'PASSWORD': DB_PASS,
            'HOST': DB_URL,
            'PORT': DB_PORT,
            'OPTIONS': {
                'sslmode': 'require' if os.environ.get("DB_TYPE") == "REMOTE" else None,
            },
        }
    }


# Password validation
# https://docs.djangoproject.com/en/5.1/ref/settings/#auth-password-validators

AUTH_PASSWORD_VALIDATORS = [
    {
        'NAME': 'django.contrib.auth.password_validation.UserAttributeSimilarityValidator',
    },
    {
        'NAME': 'django.contrib.auth.password_validation.MinimumLengthValidator',
    },
    {
        'NAME': 'django.contrib.auth.password_validation.CommonPasswordValidator',
    },
    {
        'NAME': 'django.contrib.auth.password_validation.NumericPasswordValidator',
    },
]


# Internationalization
# https://docs.djangoproject.com/en/5.1/topics/i18n/

LANGUAGE_CODE = 'en-us'

TIME_ZONE = 'UTC'

USE_I18N = True

USE_TZ = True


# Static files (CSS, JavaScript, Images)
# https://docs.djangoproject.com/en/5.1/howto/static-files/

# Static files (CSS, JavaScript, Images)
if DEBUG == False:
    STORAGE_PROVIDER = os.getenv("STORAGE_PROVIDER")
    if STORAGE_PROVIDER == "AZURE":
        # Azure blob
        STORAGES = {
            "default": {
                "BACKEND": "storages.backends.azure_storage.AzureStorage",
                "OPTIONS": {
                    "account_key": os.getenv("AZURE_STORAGE_ACCOUNT_KEY"),
                    "account_name": os.getenv("AZURE_STORAGE_ACCOUNT_NAME"),
                    "azure_container": os.getenv("AZURE_BLOB_CONTAINER_NAME"),
                    "expiration_secs": 100,
                    "location": os.getenv("AZURE_FOLDER_MEDIA_LOCATION"),
                    "custom_domain": os.getenv("AZURE_STORAGE_CUSTOM_DOMAIN"),
                    "cache_control": "public,max-age=31536000,immutable"
                },
            },
            "staticfiles": {
                "BACKEND": "storages.backends.azure_storage.AzureStorage",
                "OPTIONS": {
                    "account_key": os.getenv("AZURE_STORAGE_ACCOUNT_KEY"),
                    "account_name": os.getenv("AZURE_STORAGE_ACCOUNT_NAME"),
                    "azure_container": os.getenv("AZURE_BLOB_CONTAINER_NAME"),
                    "expiration_secs": 100,
                    "location": os.getenv("AZURE_FOLDER_STATIC_LOCATION"),
                    "custom_domain": os.getenv("AZURE_STORAGE_CUSTOM_DOMAIN"),
                    "cache_control": "public,max-age=31536000,immutable"
                },
            },
        }
        STATIC_URL = f'https://{os.getenv("AZURE_STORAGE_CUSTOM_DOMAIN")}/'
        
    else: 
        # S3
        STORAGES = {
            "default": {
                "BACKEND": "storages.backends.s3.S3Storage",
                "OPTIONS": {
                    "AWS_ACCESS_KEY_ID": os.getenv("AWS_ACCESS_KEY_ID"),
                    "AWS_SECRET_ACCESS_KEY": os.getenv("AWS_SECRET_ACCESS_KEY"),
                    "AWS_STORAGE_BUCKET_NAME": os.getenv("AWS_STORAGE_BUCKET_NAME"),
                    "AWS_S3_REGION_NAME":os.getenv("AWS_S3_REGION_NAME"),
                    "AWS_S3_CUSTOM_DOMAIN": os.getenv("AWS_S3_CUSTOM_DOMAIN"),
                    "AWS_S3_SIGNATURE_VERSION": os.getenv("AWS_S3_SIGNATURE_VERSION"),
                    "AWS_QUERYSTRING_EXPIRE": os.getenv("AWS_QUERYSTRING_EXPIRE"),
                    "AWS_LOCATION": "static",
                },
            },
            "staticfiles": {
                "BACKEND": "storages.backends.s3.S3Storage",
                "OPTIONS": {
                    "access_key": os.getenv("AWS_ACCESS_KEY_ID"),
                    "secret_key": os.getenv("AWS_SECRET_ACCESS_KEY"),
                    "bucket_name": os.getenv("AWS_STORAGE_BUCKET_NAME"),
                    "region_name": os.getenv("AWS_S3_REGION_NAME"),
                    "custom_domain": os.getenv("AWS_S3_CUSTOM_DOMAIN"),
                    "location": os.getenv("AWS_LOCATION", "static"),
                },
            },
        }
        STATIC_URL = f'https://{os.getenv("AWS_S3_CUSTOM_DOMAIN")}/'
        
else:

    STATIC_URL = '/static/' 
    STATIC_ROOT = BASE_DIR / 'staticfiles'

STATICFILES_DIRS = [
    BASE_DIR / "static",
]


# Default primary key field type
# https://docs.djangoproject.com/en/5.1/ref/settings/#default-auto-field

DEFAULT_AUTO_FIELD = 'django.db.models.BigAutoField'

AUTH_USER_MODEL = "business.BusinessUser"
