# بک‌اند سایت پرتفولیو مرتضی کرانی — FastAPI + Python

بک‌اند کامل سایت پرتفولیو با **FastAPI** و **Python**، هماهنگ با فرانت‌اند موجود.
همه‌چیز با یک دستور بالا می‌آید: API، فرم تماس با ذخیره در دیتابیس، پنل مدیریت پیام‌ها و خودِ سایت.

## امکانات

- 📨 **فرم تماس واقعی** — پیام‌ها به‌جای باز شدن برنامه ایمیل، در دیتابیس (SQLite) ذخیره می‌شوند
- 🛡️ **Rate Limiting** — حداکثر ۵ پیام به ازای هر IP در ۱۰ دقیقه (قابل تنظیم)
- ✅ **اعتبارسنجی ورودی** — نام، ایمیل و متن پیام با Pydantic بررسی می‌شوند (خطای 422)
- 🔐 **پنل مدیریت API** — مشاهده/خوانده‌شده/حذف پیام‌ها با هدر `X-Admin-Key`
- 🌐 **محتوای دوزبانه** — سرویس‌ها و پروژه‌ها (فارسی/انگلیسی) از دیتابیس ارائه می‌شوند
- ⚙️ **تنظیمات سایت پویا** — ایمیل تماس بدون استقرار مجدد، از طریق API قابل تغییر است
- 📧 **اطلاع‌رسانی ایمیلی (اختیاری)** — با تنظیم SMTP، برای هر پیام جدید ایمیل دریافت می‌کنید
- 📄 **مستندات خودکار** — Swagger UI در مسیر `/docs`
- 🌍 **CORS** آماده برای وقتی فرانت‌اند و بک‌اند روی دامنه‌های جدا هستند
- 🔁 **Fallback هوشمند** — اگر بک‌اند در دسترس نباشد، فرم به‌صورت خودکار به حالت mailto برمی‌گردد

## اجرای سریع

```bash
cd morteza-portfolio-backend

# ۱) نصب وابستگی‌ها (ترجیحاً در virtualenv)
python -m venv .venv
# ویندوز:
.venv\Scripts\activate
# لینوکس/مک:
source .venv/bin/activate

pip install -r requirements.txt

# ۲) ساخت فایل تنظیمات و تعیین کلید ادمین
cp .env.example .env
# سپس فایل .env را باز کنید و ADMIN_KEY را عوض کنید:
#   python -c "import secrets; print(secrets.token_hex(24))"

# ۳) اجرای سرور (بک‌اند + خود سایت با هم)
python run.py
```

سپس باز کنید:

| نشانی | توضیح |
|---|---|
| `http://127.0.0.1:8000` | سایت (همان فرانت‌اند، سرو شده توسط FastAPI) |
| `http://127.0.0.1:8000/docs` | مستندات Swagger |
| `http://127.0.0.1:8000/api/health` | بررسی سلامت سرویس |

برای دسترسی از شبکه/سرور: `python run.py --host 0.0.0.0 --port 8080`

## ساختار پروژه

```
morteza-portfolio-backend/
├── run.py                # نقطه ورود — اجرای uvicorn
├── requirements.txt      # وابستگی‌ها
├── .env.example          # نمونه تنظیمات (کپی کنید به .env)
├── app/
│   ├── main.py           # ساخت اپ، CORS، راترها، سرو کردن فرانت‌اند
│   ├── config.py         # تنظیمات از فایل .env
│   ├── database.py       # اتصال async به SQLite
│   ├── models.py         # مدل‌ها: پیام تماس، سرویس، پروژه، تنظیمات
│   ├── schemas.py        # اسکیمای Pydantic (اعتبارسنجی)
│   ├── security.py       # کلید ادمین، Rate Limiter، استخراج IP
│   ├── notifications.py  # اطلاع‌رسانی ایمیلی اختیاری (SMTP)
│   ├── seed.py           # داده‌های اولیه سرویس‌ها/پروژه‌ها
│   └── routers/
│       ├── health.py     # GET /api/health
│       ├── contact.py    # POST /api/contact
│       ├── content.py    # GET /api/services, /api/projects, /api/site-config
│       └── admin.py      # مدیریت پیام‌ها و تنظیمات (با کلید)
└── frontend/             # فرانت‌اند موجود + اتصال به API
    ├── index.html
    ├── styles.css        # + استایل وضعیت موفق/خطای فرم
    ├── config.js         # + تنظیم apiBase
    └── script.js         # + ارسال با fetch و fallback به mailto
```

## Endpoint ها

### عمومی

| متد | مسیر | توضیح |
|---|---|---|
| `GET` | `/api/health` | وضعیت سرویس و دیتابیس |
| `POST` | `/api/contact` | ارسال فرم تماس `{name, email, service, message, lang}` |
| `GET` | `/api/services` | فهرست خدمات (دوزبانه) |
| `GET` | `/api/projects` | فهرست نمونه‌کارها (دوزبانه) |
| `GET` | `/api/site-config` | ایمیل/واتساپ عمومی سایت |

### ادمین (هدر `X-Admin-Key` الزامی است)

| متد | مسیر | توضیح |
|---|---|---|
| `GET` | `/api/admin/messages` | فهرست پیام‌ها (پارامترهای `unread`, `limit`, `offset`) |
| `GET` | `/api/admin/messages/{id}` | یک پیام |
| `PATCH` | `/api/admin/messages/{id}` | خوانده‌شده/نخوانده `{is_read}` |
| `DELETE` | `/api/admin/messages/{id}` | حذف پیام |
| `GET` | `/api/admin/stats` | آمار: کل، خوانده‌نشده، ۷ روز اخیر |
| `PUT` | `/api/admin/site-config` | تغییر ایمیل/واتساپ `{email, whatsapp}` |

### نمونه curl

```bash
# ارسال پیام از فرم
curl -X POST http://127.0.0.1:8000/api/contact \
  -H "Content-Type: application/json" \
  -d '{"name":"سارا","email":"sara@example.ir","service":"Backend / API","message":"سلام، برای پروژه‌ای نیاز به API داریم.","lang":"fa"}'

# مشاهده پیام‌ها (به‌جای YOUR-KEY همان ADMIN_KEY فایل .env را بگذارید)
curl http://127.0.0.1:8000/api/admin/messages -H "X-Admin-Key: YOUR-KEY"

# علامت‌گذاری به‌عنوان خوانده‌شده
curl -X PATCH http://127.0.0.1:8000/api/admin/messages/1 \
  -H "X-Admin-Key: YOUR-KEY" -H "Content-Type: application/json" \
  -d '{"is_read":true}'

# تغییر ایمیل عمومی سایت
curl -X PUT http://127.0.0.1:8000/api/admin/site-config \
  -H "X-Admin-Key: YOUR-KEY" -H "Content-Type: application/json" \
  -d '{"email":"morteza@yourdomain.dev"}'
```

## تنظیمات (.env)

| متغیر | پیش‌فرض | توضیح |
|---|---|---|
| `ADMIN_KEY` | — | **حتماً عوضش کنید**؛ کلید دسترسی به endpointهای ادمین |
| `DATABASE_URL` | SQLite محلی | در صورت نیاز به PostgreSQL قابل تغییر است |
| `CORS_ORIGINS` | `*` | دامنه‌های مجاز فرانت‌اند، با کاما جدا کنید |
| `RATE_LIMIT_REQUESTS` | `5` | حداکثر پیام به ازای هر IP |
| `RATE_LIMIT_WINDOW_SECONDS` | `600` | بازه محدودیت (ثانیه) |
| `SITE_EMAIL` | `hello@example.com` | ایمیل اولیه سایت (بعداً با API هم قابل تغییر) |
| `TRUST_PROXY_HEADERS` | `0` | پشت nginx/کلودفلر `1` بگذارید تا IP واقعی کاربر استفاده شود |
| `SMTP_*` و `NOTIFY_*` | خالی | برای اطلاع‌رسانی ایمیلی هر پیام جدید |

## نحوه اتصال فرانت‌اند به بک‌اند

در `frontend/config.js`:

```js
window.PORTFOLIO_CONFIG = {
  email: "hello@example.com",
  whatsapp: "",
  apiBase: ""   // پیش‌فرض: همان دامنه (FastAPI خود سایت را سرو می‌کند)
};
```

- `apiBase: ""` → حالت عادی؛ همه‌چیز از یک سرور سرو می‌شود.
- `apiBase: "https://api.yourdomain.dev"` → فرانت‌اند روی دامنه/هاست جدا (مثلاً GitHub Pages) و بک‌اند جای دیگر.
- `apiBase: null` → API غیرفعال؛ فرم همیشه با `mailto` کار می‌کند (مثل نسخه قبل).

رفتار فرم تماس در `script.js`:

1. هنگام بارگذاری صفحه، `/api/site-config` فراخوانی می‌شود؛ اگر در دسترس بود فرم به حالت «ارسال از طریق سرور» می‌رود و ایمیل نمایشی از همان‌جا به‌روز می‌شود.
2. هنگام ارسال، پیام با `POST /api/contact` به سرور می‌رود؛ پیام موفقیت/خطا (به زبان جاری سایت) زیر دکمه نمایش داده می‌شود.
3. اگر بک‌اند در دسترس نباشد، بدون خطا به حالت `mailto` برمی‌گردد.

## استقرار روی سرور (اختیاری)

```bash
pip install -r requirements.txt
cp .env.example .env   # ADMIN_KEY را عوض کنید
python run.py --host 0.0.0.0 --port 8000
```

- **nginx:** پروکسی `location / { proxy_pass http://127.0.0.1:8000; }` و در `.env` مقدار `TRUST_PROXY_HEADERS=1`
- **systemd:** `ExecStart=/opt/morteza-portfolio-backend/.venv/bin/python run.py --host 127.0.0.1 --port 8000`
- **دیتابیس:** فایل `portfolio.db` در همان پوشه ساخته می‌شود؛ برای بکاپ منظم همان فایل را کپی کنید.
- در حالت production بهتر است `--reload` را استفاده نکنید.

> ⚠️ قبل از انتشار: مقدار `ADMIN_KEY` را حتماً به یک رشته تصادفی بلند تغییر دهید و `.env` را در مخزن قرار ندهید (در `.gitignore` هست).

## تست‌های انجام‌شده

- ✅ ارسال فرم (انگلیسی و فارسی، از مرورگر واقعی) و ذخیره در دیتابیس
- ✅ اعتبارسنجی ورودی نامعتبر (422) و Rate Limit (429 بعد از ۵ پیام)
- ✅ جریان کامل ادمین: لیست، مشاهده، خوانده‌شده، حذف، آمار، تغییر تنظیمات
- ✅ CORS برای فرانت‌اند روی دامنه جدا
- ✅ بازگشت خودکار به mailto وقتی بک‌اند خاموش است


## استقرار روی EthioDeploy

- مخزن پروژه را در GitHub قرار دهید و در EthioDeploy همان مخزن را انتخاب کنید.
- در Settings → Build مقدار Start Command را این قرار دهید:

```bash
uvicorn app.main:app --host 0.0.0.0 --port $PORT
```

- Health Check Path را روی `/api/health` قرار دهید.
- افزونه PostgreSQL رایگان را اضافه کنید تا `DATABASE_URL` خودکار تنظیم شود.
- در Environment Variables یک مقدار تصادفی بلند برای `ADMIN_KEY` ثبت کنید و `FORWARDED_ALLOW_IPS=*` را نیز اضافه کنید.
- فایل‌های دیسک برنامه در هر deploy پاک می‌شوند؛ اطلاعات فرم تماس باید در PostgreSQL نگهداری شود.
