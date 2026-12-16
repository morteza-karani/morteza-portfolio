"""Initial data: services and projects matching the portfolio frontend content."""

from sqlalchemy import func, select

from .config import settings
from .database import Base, SessionLocal, engine, set_setting
from .models import Project, Service, SiteSetting

SERVICES = [
    {
        "position": 1,
        "badge": "01 / BACKEND",
        "icon": "⌘",
        "title_en": "Backend & API development",
        "title_fa": "توسعه بک‌اند و API",
        "desc_en": "Reliable Python and FastAPI services, integrations, authentication and scalable data-driven backends.",
        "desc_fa": "توسعه سرویس‌های Python و FastAPI، اتصال سامانه‌ها، احراز هویت و بک‌اندهای مقیاس‌پذیر.",
        "tags": ["Python", "FastAPI", "REST APIs"],
    },
    {
        "position": 2,
        "badge": "02 / FRONTEND",
        "icon": "◈",
        "title_en": "Web applications",
        "title_fa": "اپلیکیشن‌های تحت وب",
        "desc_en": "Responsive, intuitive interfaces and dashboards that make complex workflows feel simple.",
        "desc_fa": "رابط‌های واکنش‌گرا و داشبوردهایی ساده و کاربردی برای فرایندهای پیچیده.",
        "tags": ["React", "JavaScript", "UI systems"],
    },
    {
        "position": 3,
        "badge": "03 / INTELLIGENCE",
        "icon": "✳",
        "title_en": "AI-powered solutions",
        "title_fa": "راهکارهای مبتنی بر هوش مصنوعی",
        "desc_en": "Practical AI features, assistant workflows and integrations designed around real business needs.",
        "desc_fa": "قابلیت‌های کاربردی AI، دستیارهای هوشمند و اتصال سرویس‌ها متناسب با نیاز کسب‌وکار.",
        "tags": ["AI APIs", "Automation", "Workflows"],
    },
    {
        "position": 4,
        "badge": "04 / DELIVERY",
        "icon": "↗",
        "title_en": "Product engineering",
        "title_fa": "مهندسی محصول",
        "desc_en": "From an early prototype to a production-ready platform, with clear communication and steady delivery.",
        "desc_fa": "از نمونه اولیه تا پلتفرم آماده انتشار، با ارتباط شفاف و تحویل مرحله‌ای.",
        "tags": ["Architecture", "Deployment", "Maintenance"],
    },
]

PROJECTS = [
    {
        "position": 1,
        "title": "Academy Management System",
        "type_en": "WEB PLATFORM · MANAGEMENT",
        "type_fa": "پلتفرم وب · مدیریت",
        "desc_en": "A multi-role academy platform concept for managing learning operations, users and administrative workflows.",
        "desc_fa": "طرح یک سامانه چندنقشی برای مدیریت فرایندهای آموزشی، کاربران و امور اجرایی مجموعه‌های آموزشی.",
        "visual": "academy-visual",
        "label_en": "01 — EDUCATION PLATFORM",
        "label_fa": "01 — پلتفرم آموزشی",
        "tags": ["React", "Python", "PostgreSQL"],
    },
    {
        "position": 2,
        "title": "NOVA Security Platform",
        "type_en": "AI PRODUCT · SECURITY",
        "type_fa": "محصول هوش مصنوعی · امنیت",
        "desc_en": "A Windows-first security assessment workspace concept connecting project management, authorized lab tooling and AI-assisted analysis.",
        "desc_fa": "طرح یک محیط ویندوزی ارزیابی امنیت با مدیریت پروژه، ابزارهای آزمایشگاهی مجاز و تحلیل کمکی هوش مصنوعی.",
        "visual": "nova-visual",
        "label_en": "02 — SECURITY TOOLING",
        "label_fa": "02 — ابزار امنیتی",
        "tags": ["Python", "AI integration", "Security workflows"],
    },
]


async def seed_if_empty() -> None:
    """Insert the initial content only when the tables are still empty."""
    async with SessionLocal() as session:
        service_count = await session.scalar(select(func.count()).select_from(Service))
        if not service_count:
            session.add_all(Service(**item) for item in SERVICES)

        project_count = await session.scalar(select(func.count()).select_from(Project))
        if not project_count:
            session.add_all(Project(**item) for item in PROJECTS)

        if await session.get(SiteSetting, "contact_email") is None:
            await set_setting(session, "contact_email", settings.site_email)
        if await session.get(SiteSetting, "whatsapp") is None:
            await set_setting(session, "whatsapp", settings.site_whatsapp)

        await session.commit()


async def init_db() -> None:
    """Create tables if needed and seed initial data."""
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
    await seed_if_empty()
