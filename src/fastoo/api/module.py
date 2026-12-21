import contextvars
import os

from fastoo.api.errors import FastooError
from fastoo.api.templates import render_template
from fastoo.api.verify import verify_module

# request in context var: module object is shared across concurrent
# requests, a plain attribute leaks one request into another task
_current_request: contextvars.ContextVar = contextvars.ContextVar(
    "fastoo_current_request", default=None
)


class ReqMan:
    def __init__(self, module, request):
        self.module = module
        self.request = request
        self._token = None

    def __enter__(self):
        self._token = _current_request.set(self.request)
        return self.module

    def __exit__(self, type, value, traceback):
        _current_request.reset(self._token)


class Module:
    def __init__(self, path, templates="templates", render_own_templates=False):
        '''
        path: __file__
        '''
        self.path = path
        self.base_dir = os.path.dirname(os.path.abspath(path))
        self.info_toml_path = os.path.join(self.base_dir, "info.toml")

        if render_own_templates:
            self.templates = os.path.join(self.base_dir, templates)
        else:
            self.templates = templates

        info = verify_module(self)

        self.url_prefix = info["base"]["url_prefix"]

    @property
    def request(self):
        return _current_request.get()

    def set(self, request):
        return ReqMan(self, request)

    def render_template(self, path, template_vars):
        request = self.request
        if request is None:
            raise FastooError(
                "Please call <with module.set(request) as m:> to set the current request"
            )

        return render_template(path, template_vars, request, directory=self.templates)
