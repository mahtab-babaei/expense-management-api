## 1. Overview

در این پروژه قابلیت پشتیبانی از چند زبان (Internationalization یا i18n) به برنامه مدیریت هزینه پیاده‌سازی شده است.

در حال حاضر دو زبان فارسی (fa) و انگلیسی (en) پشتیبانی می‌شوند. زبان موردنظر کاربر از طریق هدر HTTP با نام `Accept-Language` تشخیص داده می‌شود.

در صورتی که زبان درخواست پشتیبانی نشود یا هدر ارسال نشده باشد، زبان فارسی به‌عنوان زبان پیش‌فرض انتخاب می‌شود.

## 2. Project Structure

ساختار مربوط به چندزبانی به شکل زیر طراحی شده است:

- `app/i18n/dependencies.py`: تشخیص زبان درخواست و انتخاب مترجم مناسب با استفاده از Dependency Injection.
- `app/i18n/translator.py`: بارگذاری فایل‌های ترجمه با استفاده از کتابخانه gettext و کش کردن مترجم‌ها با `lru_cache`.
- `app/i18n/locales/`: محل نگهداری فایل‌های ترجمه هر زبان.
- `messages.po`: فایل حاوی متن‌های اصلی و ترجمه‌شده.
- `messages.mo`: فایل کامپایل‌شده‌ای که برای بارگذاری ترجمه‌ها توسط gettext استفاده می‌شود.

## 3. Language Detection and Translation

برای تشخیص زبان از هدر `Accept-Language` استفاده شده است.

زبان‌های پشتیبانی‌شده در `dependencies.py` تعریف شده‌اند.

تابع `get_current_translator` زبان درخواست را بررسی کرده و تابع ترجمه مناسب را برمی‌گرداند.

برای بارگذاری ترجمه‌ها از کتابخانه استاندارد `gettext` استفاده شده است. همچنین با استفاده از `lru_cache` از بارگذاری مکرر فایل‌های ترجمه جلوگیری می‌شود.

## 4. Dependency Injection

برای دسترسی به تابع ترجمه در endpointها از سیستم Dependency Injection فریم‌ورک FastAPI استفاده شده است:

`Depends(get_current_translator)`

به این ترتیب، هر endpoint می‌تواند بدون نیاز به پیاده‌سازی مجدد منطق تشخیص زبان، پیام‌های موردنظر خود را ترجمه کند.

مثال:

`translate("user not found")`

## 5. Sample Translations

نمونه‌ای از ترجمه‌های پیاده‌سازی‌شده:

| English | Persian |
|---|---|
| User not found | کاربر یافت نشد |
| Invalid token | توکن نامعتبر است |
| Invalid password | رمز عبور نامعتبر است |
| User registered successfully | کاربر با موفقیت ثبت‌نام شد |
| User logged in successfully | کاربر با موفقیت وارد شد |
| Item not found | آیتم یافت نشد |

## 6. Implemented Endpoints

قابلیت چندزبانی در endpointهای مختلف پروژه مدیریت هزینه اعمال شده است، از جمله:

- User Registration
- User Login
- Refresh Token
- Logout
- Expense Retrieval
- Expense Update
- Expense Deletion

پیام‌های متنی و خطاهای مربوط به این endpointها متناسب با زبان انتخاب‌شده توسط کاربر برگردانده می‌شوند.

## 7. Adding a New Language

برای اضافه کردن زبان جدید مراحل زیر انجام می‌شود:

1. اضافه کردن کد زبان جدید به مجموعه `SUPPORTED_LANGUAGES`.
2. ایجاد پوشه زبان جدید در مسیر `app/i18n/locales/`.
3. ایجاد فایل `messages.po` در مسیر `LC_MESSAGES`.
4. اضافه کردن ترجمه پیام‌های موردنیاز به فایل PO.
5. کامپایل فایل PO به MO با استفاده از Babel.
6. تست ترجمه زبان جدید با ارسال هدر `Accept-Language`.

دستور کامپایل فایل‌های ترجمه:

`pybabel compile -d app/i18n/locales -D messages`

## 8. Challenges and Important Considerations

- انتخاب زبان پیش‌فرض در صورت ارسال نشدن هدر یا پشتیبانی نشدن زبان درخواست.
- جلوگیری از تکرار منطق ترجمه در endpointهای مختلف با استفاده از Dependency Injection.
- استفاده از فایل‌های PO و MO برای مدیریت و بارگذاری ترجمه‌ها.
- استفاده از کش برای جلوگیری از بارگذاری مکرر فایل‌های ترجمه.
- نگهداری متن‌های اصلی به‌صورت یکسان در تمام فایل‌های ترجمه برای جلوگیری از ناسازگاری.

