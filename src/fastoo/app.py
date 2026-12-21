from fastapi import FastAPI
from fastoo.api.file import get_folders

import importlib
import os 
import sys 

# from modules.auth.view import router as login_router   #new 

base_path = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, base_path)

def include_router(app):
    modules_dir = os.path.join(base_path, "modules")
    if not os.path.isdir(modules_dir):
        return
    for module in get_folders(modules_dir):
        if module.startswith(".") or module == "__pycache__":
            continue
        module_view = importlib.import_module(f"modules.{module}.view")
        try:
            getattr(module_view, "router")
        except AttributeError:
            raise Exception(f"fastoo error> module {module} should contain a router")
        app.include_router(module_view.router, prefix="")  


from contextlib import asynccontextmanager
import logging
from fastoo.api.database import init_db

logger = logging.getLogger(__name__)

@asynccontextmanager
async def lifespan(app: FastAPI):
    try:
        await init_db()
    except Exception:
        logger.exception("fastoo> database init failed")
        raise
    yield


def create_application():
    app = FastAPI(lifespan=lifespan)
    include_router(app)
    return app


app = create_application()