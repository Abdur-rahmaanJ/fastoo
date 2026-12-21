from fastoo.api.errors import ModuleError
from fastoo.api.file import path_exists

try:
    import tomllib  # python >= 3.11
except ModuleNotFoundError:
    import tomli as tomllib


def verify_module(module):
    if not path_exists(module.info_toml_path):
        raise ModuleError(
            f"fastoo-error> module should contain info.toml file for module {module.path}"
        )

    with open(module.info_toml_path, "rb") as f:
        toml_content = tomllib.load(f)

    if "base" not in toml_content:
        raise ModuleError(
            f"fastoo-error> info.toml should contain a section named [base] for module {module.path}"
        )

    if "url_prefix" not in toml_content["base"]:
        raise ModuleError(
            f'fastoo-error> [base] section in info.toml should contain url_prefix="/path" for module {module.path}'
        )

    return toml_content
