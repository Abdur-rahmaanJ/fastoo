# Changelog

Emojilog format ([legend](https://compileralchemy.substack.com/p/emojilog-the-incredible-case-of-emojis)):

```
🎉 features
🔥 big features
🔧 fixes/tests/chores
🖌️ artistic/visual changes
✨ stability/resilience changes
📑 documentation
🛩️ deployment related changes
```

0.2.0
🔧 convert lower() to casefold, README update
🎉 async sqlmodel database support (aiosqlite, lifespan init)
🔧 add click, jinja2, greenlet deps; dedupe fastapi; pytest to dev extras
🔧 init.py layout-aware import, db startup errors logged + raised
🔧 wheel ships templates + info.toml (scaffold broken from PyPI before)
🔧 starlette new TemplateResponse signature (500 on render)
🔧 cwd-independent module discovery, skip junk dirs
✨ env config: FASTOO_ENV, .env, FASTOO_DATABASE_URL, FASTOO_SQL_ECHO
🔧 dead code purge, ruff + pytest config
🛩️ test CI on python 3.10/3.13
🔧 url validator regex rebuilt + validator tests
🔧 requires-python >=3.10, drop pyyaml
✨ typed errors FastooError/ModuleError
✨ request moved to ContextVar (concurrent-safe)
🔧 tomllib, single-source database.py, no theme junk in scaffold
📑 scaffold tree, module path typos, errors section
🛩️ bump 0.2.0, add publish.sh

0.1.4: 🎉 Added validators api (is_valid_url, is_valid_slug, verify_slug)

0.1.3: 🎉 Modules include starlette_wtf forms

0.1.2
🎉 fastoo module command creates new modules
🔧 empty modules folder when -m not passed
🔧 templating when creating html file in modules
🖌️ checkmark output when app or module created
📑 create module docs

0.1.1
🔥 Project skeleton: app factory, settings, render_template, module api
🔧 file utils (trymkfile, trymkdir, path helpers)
🎉 fastoo new command scaffolds projects
🎉 auto route inclusion from modules/, router existence check
🎉 default module with basic web page
🛩️ pypi upload fix, python-publish action
📑 config, templates, module, new command docs
