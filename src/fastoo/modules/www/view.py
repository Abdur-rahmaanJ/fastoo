from typing import Annotated

from fastapi import APIRouter, Depends, Request
from init import get_settings
from pydantic_settings import BaseSettings

from fastoo.api.module import Module

module = Module(__file__, render_own_templates=True)
router = APIRouter(prefix=module.url_prefix, include_in_schema=False)


@router.get("/")
def login(request: Request, settings: Annotated[BaseSettings, Depends(get_settings)]):
    with module.set(request):
        return module.render_template("index.html", {"app_name": settings.app_name})


