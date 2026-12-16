"""Public content endpoints: services, projects and site configuration."""

from fastapi import APIRouter, Depends
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from ..config import settings
from ..database import get_session, get_setting
from ..models import Project, Service
from ..schemas import ProjectOut, ServiceOut, SiteConfigOut

router = APIRouter()


@router.get("/services", response_model=list[ServiceOut], summary="List services")
async def list_services(session: AsyncSession = Depends(get_session)) -> list[Service]:
    result = await session.execute(select(Service).order_by(Service.position, Service.id))
    return list(result.scalars().all())


@router.get("/projects", response_model=list[ProjectOut], summary="List projects")
async def list_projects(session: AsyncSession = Depends(get_session)) -> list[Project]:
    result = await session.execute(select(Project).order_by(Project.position, Project.id))
    return list(result.scalars().all())


@router.get("/site-config", response_model=SiteConfigOut, summary="Public site configuration")
async def get_site_config(session: AsyncSession = Depends(get_session)) -> SiteConfigOut:
    email = await get_setting(session, "contact_email", settings.site_email)
    whatsapp = await get_setting(session, "whatsapp", settings.site_whatsapp)
    return SiteConfigOut(email=email, whatsapp=whatsapp)
