# fastoo

[![PyPI Downloads](https://static.pepy.tech/badge/fastoo)](https://pepy.tech/projects/fastoo)

A powerful framework for dealing with FastAPI apps. 

It includes various utilities for building big FastAPI apps, including templates and modules.

## Quickstart

-m means add default modules

```
python -m pip install fastoo
fastoo new blog -m
cd blog
uvicorn app:app --reload
```

### More commands

```
fastoo module bing
```

Creates a new module named bing in modules/

Url defined in info.toml.

Can be changed to what we want. Default is /module_name

### Configs

Profile picked by env var `FASTOO_ENV` (development, production, testing).
Default is development. Values read from env / `.env` too
(`APP_NAME`, `ADMIN_EMAIL`, `ITEMS_PER_USER`).

In your apps import get_settings from init

Database env vars: `FASTOO_DATABASE_URL` (default
`sqlite+aiosqlite:///./database.db`), `FASTOO_SQL_ECHO=1` to log SQL.


### Render templates 

consider this — layout after `fastoo new blog -m`

```
blog/
├── app.py
├── config.py
├── database.py
├── __init__.py
├── init.py
├── requirements.txt
└── modules
    └── www
        ├── business.py
        ├── forms.py
        ├── info.toml
        ├── models.py
        ├── templates
        │   └── index.html
        └── view.py
```

imports 

```python


from fastoo.api.module import Module

from fastapi import APIRouter
from fastapi import Request
from fastapi import Depends

from typing import Annotated

from pydantic_settings import BaseSettings

from init import get_settings

```
If we set render_own_templates to True, render_template will look in a folder called templates in the modules folder 

```python

router = APIRouter(include_in_schema=False)
module = Module(__file__, render_own_templates=True)

@router.get("/login/")
def login(request: Request):
    with module.set(request) as m:
        return module.render_template("abc.html", {})
```

This can be overriden using 

```py
module = Module(__file__, render_own_templates=True, templates="custom/path")
```

If you don't want the whole goodies, just call


```py
from fastoo import render_template
...

    return render_template("template/path", {}, request, directory="custom/templates/path")
```

## Database Support (SQLModel)

Fastoo includes built-in support for **SQLModel** (async with `aiosqlite`).
`database.py` is included in your project root.

### Defining Models

In your `modules/yourmodule/models.py`:

```python
from typing import Optional
from sqlmodel import Field, SQLModel

class Hero(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    name: str
    secret_name: str
    age: Optional[int] = None
```

### Using the Session

In your `view.py`:

```python
from database import get_session
from sqlmodel import select
from sqlalchemy.ext.asyncio import AsyncSession
from fastapi import Depends

@router.get("/heroes")
async def read_heroes(session: AsyncSession = Depends(get_session)):
    result = await session.exec(select(Hero))
    heroes = result.all()
    return heroes
```

## Modules

Modules must contain info.toml like this

```toml
[base]
url_prefix = "/auth"
```

A module includes 

- view.py
- forms.py # starlette-wtf forms
- models.py 
- info.toml
- business.py # view logic goes here

## Validation

fastoo.api.validators has these helpful features

- verify_slug # for wtf forms
- is_valid_url
- is_valid_slug
- is_empty_str
- is_alpha_num_underscore

## Errors

All fastoo errors derive from `FastooError`:

```python
from fastoo.api.errors import FastooError, ModuleError
```

- `ModuleError` — module missing/misconfigured (info.toml, router)
- `FastooError` — base class, e.g. `render_template` called outside
  `with module.set(request)` 
