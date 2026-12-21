class FastooError(Exception):
    """Base class for all fastoo errors."""


class ModuleError(FastooError):
    """Module missing or misconfigured (info.toml, router, layout)."""
