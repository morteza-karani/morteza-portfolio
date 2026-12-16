# بک‌اند سایت پرتفولیو مرتضی کرانی — FastAPI + Python

بک‌اند کامل سایت پرتفولیو با **FastAPI** و **Python**، هماهنگ با فرانت‌اند موجود.

همه‌چیز با یک دستور بالا می‌آید: API، فرم تماس با ذخیره در دیتابیس، پنل مدیریت پیام‌ها و خودِ سایت.

## امکانات

- 📨 **فرم تماس واقعی** — پیام‌ها در دیتابیس SQLite ذخیره می‌شوند.
- 🛡️ **Rate Limiting** — حداکثر ۵ پیام به ازای هر IP در ۱۰ دقیقه (قابل تنظیم).
- ✅ **اعتبارسنجی ورودی** — نام، ایمیل و متن پیام با Pydantic بررسی می‌شوند.
- 🔐 **پنل مدیریت API** — مشاهده، علامت‌گذاری و حذف پیام‌ها با هدر `X-Admin-Key`.
- 🌐 **محتوای دوزبانه** — سرویس‌ها و پروژه‌ها به فارسی و انگلیسی ارائه می‌شوند.
- ⚙️ **تنظیمات سایت پویا** — ایمیل تماس از طریق API قابل تغییر است.
- 📧 **اطلاع‌رسانی ایمیلی اختیاری** — با تنظیم SMTP.
- 📄 **مستندات خودکار** — Swagger UI در مسیر `/docs`.
- 🌍 **CORS** — پشتیبانی از فرانت‌اند روی دامنه‌های جدا.
- 🔁 **Fallback هوشمند** — در صورت در دسترس نبودن بک‌اند، فرم به حالت `mailto` برمی‌گردد.

## اجرای سریع

```bash
cd morteza-portfolio-backend

python -m venv .venv

# ویندوز:
.venv\Scripts\activate

# لینوکس و مک:
source .venv/bin/activate

pip install -r requirements.txt

# ساخت فایل تنظیمات
cp .env.example .env

# مقدار ADMIN_KEY را در فایل .env به یک رشته تصادفی بلند تغییر دهید.

python run.py
```

سپس آدرس‌های زیر را باز کنید:

| نشانی | توضیح |
|---|---|
| `http://127.0.0.1:8000` | سایت |
| `http://127.0.0.1:8000/docs` | مستندات Swagger |
| `http://127.0.0.1:8000/api/health` | بررسی سلامت سرویس |

برای دسترسی از شبکه یا سرور:

```bash
python run.py --host 0.0.0.0 --port 8080
```

## ساختار پروژه

```text
morteza-portfolio-backend/
├── run.py
├── requirements.txt
├── .env.example
├── app/
│   ├── main.py
│   ├── config.py
│   ├── database.py
│   ├── models.py
│   ├── schemas.py
│   ├── security.py
│   ├── notifications.py
│   ├── seed.py
│   └── routers/
│       ├── health.py
│       ├── contact.py
│       ├── content.py
│       └── admin.py
└── frontend/
    ├── index.html
    ├── styles.css
    ├── config.js
    └── script.js
```

## Endpoint ها

### عمومی

| متد | مسیر | توضیح |
|---|---|---|
| `GET` | `/api/health` | وضعیت سرویس و دیتابیس |
| `POST` | `/api/contact` | ارسال فرم تماس |
| `GET` | `/api/services` | فهرست خدمات |
| `GET` | `/api/projects` | فهرست پروژه‌ها |
| `GET` | `/api/site-config` | تنظیمات عمومی سایت |

### ادمین

تمام درخواست‌های این بخش به هدر `X-Admin-Key` نیاز دارند.

| متد | مسیر | توضیح |
|---|---|---|
| `GET` | `/api/admin/messages` | فهرست پیام‌ها |
| `GET` | `/api/admin/messages/{id}` | مشاهده یک پیام |
| `PATCH` | `/api/admin/messages/{id}` | تغییر وضعیت خوانده‌شدن |
| `DELETE` | `/api/admin/messages/{id}` | حذف پیام |
| `GET` | `/api/admin/stats` | آمار پیام‌ها |
| `PUT` | `/api/admin/site-config` | تغییر تنظیمات سایت |

## نمونه درخواست‌ها

ارسال پیام:

```bash
curl -X POST http://127.0.0.1:8000/api/contact \
  -H "Content-Type: application/json" \
  -d '{"name":"Sara","email":"sara@example.com","service":"Backend / API","message":"Hello","lang":"en"}'
```

مشاهده پیام‌ها:

```bash
curl http://127.0.0.1:8000/api/admin/messages \
  -H "X-Admin-Key: YOUR-KEY"
```

علامت‌گذاری پیام به‌عنوان خوانده‌شده:

```bash
curl -X PATCH http://127.0.0.1:8000/api/admin/messages/1 \
  -H "X-Admin-Key: YOUR-KEY" \
  -H "Content-Type: application/json" \
  -d '{"is_read":true}'
```

## تنظیمات محیطی (.env)

| متغیر | پیش‌فرض | توضیح |
|---|---|---|
| `ADMIN_KEY` | — | کلید محرمانه دسترسی به API مدیریت |
| `DATABASE_URL` | SQLite محلی | آدرس فایل پایگاه داده SQLite |
| `CORS_ORIGINS` | `*` | دامنه‌های مجاز فرانت‌اند |
| `RATE_LIMIT_REQUESTS` | `5` | حداکثر تعداد پیام |
| `RATE_LIMIT_WINDOW_SECONDS` | `600` | بازه محدودیت بر حسب ثانیه |
| `SITE_EMAIL` | `hello@example.com` | ایمیل اولیه سایت |
| `TRUST_PROXY_HEADERS` | `0` | تنظیم استفاده از هدرهای پروکسی |
| `SMTP_*` و `NOTIFY_*` | خالی | تنظیمات اطلاع‌رسانی ایمیلی |

## اتصال فرانت‌اند به بک‌اند

در فایل `frontend/config.js`:

```js
window.PORTFOLIO_CONFIG = {
  email: "hello@example.com",
  whatsapp: "",
  apiBase: ""
};
```

- `apiBase: ""` یعنی API و سایت از یک سرور ارائه می‌شوند.
- `apiBase: "https://api.example.com"` برای زمانی است که فرانت‌اند و بک‌اند جدا باشند.
- `apiBase: null` ارتباط API را غیرفعال می‌کند و فرم از `mailto` استفاده خواهد کرد.

## استقرار روی سرور

نصب وابستگی‌ها:

```bash
pip install -r requirements.txt
```

اجرای برنامه:

```bash
python run.py --host 0.0.0.0 --port 8000
```

در محیط عملیاتی:

- مقدار `ADMIN_KEY` را به یک رشته تصادفی و طولانی تغییر دهید.
- فایل `.env` را در GitHub قرار ندهید.
- از اجرای برنامه با `--reload` در محیط عملیاتی خودداری کنید.
- فایل `portfolio.db` را به‌صورت منظم پشتیبان‌گیری کنید.
- برای نگهداری دائمی اطلاعات در محیط‌های کانتینری، فضای ذخیره‌سازی پایدار برای فایل دیتابیس در نظر بگیرید.

## تست‌های انجام‌شده

- ارسال فرم تماس به زبان فارسی و انگلیسی
- ذخیره پیام‌ها در دیتابیس
- اعتبارسنجی ورودی‌های نامعتبر
- محدودسازی تعداد درخواست‌ها
- مشاهده، خواندن و حذف پیام‌ها
- مدیریت تنظیمات سایت
- بررسی CORS
- بازگشت خودکار به حالت `mailto` در صورت خاموش بودن بک‌اند

