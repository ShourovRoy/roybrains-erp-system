# 🚀 RoyBrains- MogTok Erp system Development and Deployment with Docker, Nginx, and Certbot

This repository provides a production-ready setup for deploying a RoyBrains- MogTok Erp Django application using **Docker Compose**, **Nginx**, and **Certbot (Let's Encrypt SSL)**.

---

## 📋 Requirements

### For Local (Non-Docker) Development

* Python **3.14+** (Minimum required for better support)
* pip (latest version recommended)

### For Docker Deployment

Before starting, make sure you have:

* Docker
* Docker Compose
* A registered domain name pointing to your server IP

---

## 🖥️ Local Development (Without Docker)

If you want to run the project without Docker:

---

### 1️⃣ Create Virtual Environment (Recommended)

First, create and activate a virtual environment:

#### Linux / macOS

```bash
python3 -m venv venv
source venv/bin/activate
```

#### Windows (PowerShell)

```powershell
python -m venv venv
venv\Scripts\activate
```

After activation, your terminal should show `(venv)`.

---

### 2️⃣ Install Dependencies

Make sure Python **3.14+** is installed, then run:

For Local Development Comment out the following packages from ```requirements.txt```

```
# psycopg[c]==3.2.12
psycopg==3.2.12
psycopg-binary==3.2.12
```

And for Production (Docker) Comment out the following packages from ```requirements.txt```

```
psycopg[c]==3.2.12
# psycopg==3.2.12
# psycopg-binary==3.2.12
```

> **Important** 👉🏽 For docker build test or production only supported version of psycopg is `psycopg[c]==3.2.12` for now.

After choosing right version of packages for development and production you can run the following command to install the required packages.

```bash
pip install --upgrade pip
pip install -r requirements.txt
```

---

### 3️⃣ Configure Environment Variables

Create a `.env` file and set required values (see below).

---

### 4️⃣ Run Migrations and Server

```bash
python manage.py migrate
python manage.py runserver
```

Your app will be available at:

```
http://127.0.0.1:8000/
```

---

## 📁 Environment Configuration

Create a `.env` file in the project root using the following template:

### `.env.example`

```env
ENVIRONMENT="PRODUCTION" # PRODUCTION OR DEVELOPMENT

# APP SECRET
APP_SECRET=ajfnbalenflwkrmpomvg;lwrmgv;ladmvlkndlkvwnrlkgnlksndv.krnbkwrntbjjlnkr

# hosts
# allow single host: example.com and for multiple hosts: example.com,learn.example.com
ALLOWED_HOSTS=example.com
# allow single CSRF_TRUSTED_ORIGINS: https://learn.example.com and for multiple hosts: https://learn.example.com,https://example.com
CSRF_TRUSTED_ORIGINS=https://learn.example.com,https://example.com

# database type
DB_TYPE="LOCAL" # LOCAL or REMOTE

# database
DB_URL=ep-ad-df-182938-pooler.asp-southeast-2.aws.neon.tech
DB_PASS=akjncadlcoirv
DB_USER=admin_mk
DB_NAME=root-db
DB_PORT=5432

# STORAGE PROVIDER
STORAGE_PROVIDER=AZURE # AZURE Or S3

# aws key
AWS_ACCESS_KEY_ID=lksamnSKFAMNELKFNMLA
AWS_SECRET_ACCESS_KEY=acfaAMDFLAKMFNLgthrtsdvfgetgh

# s3 bucket
AWS_STORAGE_BUCKET_NAME=example-bucket
AWS_S3_REGION_NAME=ap-south-1
AWS_S3_SIGNATURE_VERSION=s3v4
AWS_QUERYSTRING_EXPIRE=3600
AWS_S3_CUSTOM_DOMAIN=ajhbcakdhadfaefkdbjv.cloudfront.net # aws s3 bucket domain or cloudfront domain connected with s3 bucket
AWS_LOCATION=static

# Azure Blob
AZURE_STORAGE_ACCOUNT_NAME=storageaccountname
AZURE_BLOB_CONTAINER_NAME=BLOB-CONTAINER-NAME
AZURE_STORAGE_ACCOUNT_KEY=LKDMAEMFKLADMKDMVLADNVL
AZURE_FOLDER_STATIC_LOCATION=static
AZURE_FOLDER_MEDIA_LOCATION=media
AZURE_STORAGE_CUSTOM_DOMAIN=storageaccountname.blob.core.windows.net
```

> ⚠️ **Important:** Never commit your real `.env` file to GitHub.

You have two options to choose which is also recommended in production deployment. Select the storage api between `AZURE` or `S3`

```env
# An example to set S3 compatible api
STORAGE_PROVIDER=S3
```

If you select `STORAGE_PROVIDER=S3` then you only need to set the values of the following environment variables in **.env** file:

```env
# aws key
AWS_ACCESS_KEY_ID=lksamnSKFAMNELKFNMLA
AWS_SECRET_ACCESS_KEY=acfaAMDFLAKMFNLgthrtsdvfgetgh

# s3 bucket
AWS_STORAGE_BUCKET_NAME=example-bucket
AWS_S3_REGION_NAME=ap-south-1
AWS_S3_SIGNATURE_VERSION=s3v4
AWS_QUERYSTRING_EXPIRE=3600
AWS_S3_CUSTOM_DOMAIN=ajhbcakdhadfaefkdbjv.cloudfront.net # aws s3 bucket domain or cloudfront domain connected with s3 bucket
AWS_LOCATION=static
```

Or if you have choosen Azure Blob Storage and Container `STORAGE_PROVIDER=AZURE`, then you only need to set the values of the following environment variables in **.env** file:

```env
# Azure Blob
AZURE_STORAGE_ACCOUNT_NAME=storageaccountname
AZURE_BLOB_CONTAINER_NAME=BLOB-CONTAINER-NAME
AZURE_STORAGE_ACCOUNT_KEY=LKDMAEMFKLADMKDMVLADNVL
AZURE_FOLDER_STATIC_LOCATION=static
AZURE_FOLDER_MEDIA_LOCATION=media
AZURE_STORAGE_CUSTOM_DOMAIN=storageaccountname.blob.core.windows.net
```

>  #### 👉🏽 **Note:** You need to set if the database is `LOCAL` or `REMOTE` if you set the value `REMOTE` it means you the connection requires SSL which is common for remote databases.

```env
# database type
DB_TYPE="LOCAL" # LOCAL or REMOTE
```

---

## 🗄️ PostgreSQL Required Extension (Important)

Before running the application for the first time, you must enable the `pg_trgm` extension in your PostgreSQL database.

This extension is required for advanced text search and similarity features used in the system.

### Run This SQL Command

Connect to your PostgreSQL database and execute:

```sql
CREATE EXTENSION IF NOT EXISTS pg_trgm;
```

### Example (Using psql)

```bash
psql -h <DB_HOST> -U <DB_USER> -d <DB_NAME>
```

Then run:

```sql
CREATE EXTENSION IF NOT EXISTS pg_trgm;
```

> ⚠️ **Note:** Make sure your database user has sufficient privileges to create extensions.

---

## ⚙️ Django Database (Development Only)

For local development without password authentication, configure your database in:

### `core/settings.py`

```python
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.postgresql',
        'NAME': DB_NAME,
        'HOST': DB_URL,
        'PORT': DB_PORT # default postgres port 5432
    }
}
```

Use this only in development mode.

But to control the **Production** or **Development** database you can always set it by configuring in:

### `.env`

```
ENVIRONMENT="PRODUCTION" # PRODUCTION OR DEVELOPMENT
```

> `PRODUCTION` value will run database in production mode and `DEVELOPMENT` will be responsible for development mode

---

## 🌐 Nginx Configuration

Edit the domain name in:

### `nginx/nginx.conf`

Replace `{domain.com}` with your actual domain.

```nginx
server_name {domain.com};
```

And in SSL section:

```nginx
ssl_certificate     /etc/letsencrypt/live/{domain.com}/fullchain.pem;
ssl_certificate_key /etc/letsencrypt/live/{domain.com}/privkey.pem;
server_name {domain.com};
```

### HTTP (Before SSL)

Initially, keep only port **80** enabled to generate SSL certificates.

### HTTPS (After SSL)

Once certificates are generated, uncomment the `443` block and enable HTTPS redirect.

---

## 🔐 Certbot Configuration

Edit `docker-compose.yml` and replace email and domain in the Certbot service.

### Example

```yaml
certbot:
  image: certbot/certbot
  container_name: certbot
  profiles: ["certbot"]
  volumes:
    - ./certbot/conf:/etc/letsencrypt
    - ./certbot/www:/var/www/certbot
  command: certonly --webroot -w /var/www/certbot \
    --email your@email.com \
    -d yourdomain.com \
    --agree-tos
```

Replace:

* `your@email.com`
* `yourdomain.com`

---

## 🐳 Docker Build Dependency Requirement

For successful Docker image builds, **only the following PostgreSQL driver version is supported**:

```
psycopg[c]==3.2.12
```

### ⚠️ Important

Before building Docker images or running `docker compose`, make sure:

* All `psycopg`, `psycopg2`, `psycopg-binary`, or other variants
* Are **replaced with**:

```
psycopg[c]==3.2.12
```

In your `requirements.txt` file.

Example:

```txt
psycopg[c]==3.2.12
```

Failure to do this may cause Docker build errors.

---

## 🚀 Deployment Steps

### 1️⃣ Build and Generate SSL Certificate

Run Certbot profile first:

```bash
docker compose --profile certbot up --build
```

This will:

* Start Nginx
* Verify domain
* Generate SSL certificates

---

### 2️⃣ Enable HTTPS in Nginx

After certificates are created:

1. Uncomment `443` SSL block
2. Enable HTTPS redirect
3. Comment temporary HTTP settings

Then reload containers.

---

### 3️⃣ Start All Services

Run:

```bash
docker compose up -d
```

This will start all production services.

---

### 4️⃣ Restart Services (If Needed)

To stop and restart:

```bash
docker compose down
docker compose up -d
```

---

## 🔄 Re-deployment

If you make changes:

```bash
docker compose down
docker compose up --build -d
```

---

## 📌 Notes

* Make sure your domain DNS is pointing to your server IP
* Ports **80** and **443** must be open
* Certificates are stored in `./certbot/conf`
* Certbot auto-renew can be added later using cron

---

## 🤝 Contribution

Contributions are welcome!

Feel free to:

* Improve documentation
* Add automation
* Enhance security

Create a pull request anytime.

---

## 📞 Support

If you face any issues, open an issue in the repository or contact the maintainer.

Happy Deploying! 🚀