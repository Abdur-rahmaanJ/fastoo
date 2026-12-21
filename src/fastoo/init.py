from functools import lru_cache

if __package__:
    # installed package: fastoo.init
    from fastoo.config import get_profile, profiles
else:
    # scaffolded project: flat layout, config.py at project root
    from config import get_profile, profiles


@lru_cache
def get_settings():
    return profiles[get_profile()]()


# backward compat: settings resolved at import
settings = get_settings()
