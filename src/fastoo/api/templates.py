from fastapi.templating import Jinja2Templates


def render_template(template_path, template_vars: dict, request, directory="templates"):
    templates = Jinja2Templates(directory=directory)
    # copy: never mutate caller's dict
    context = {**template_vars, "request": request}
    return templates.TemplateResponse(request, template_path, context)
