from functools import lru_cache

if __package__:
    # installed package: fastoo.init
    from fastoo.config import profiles
else:
    # scaffolded project: flat layout, config.py at project root
    from config import profiles

settings = profiles["development"]()

@lru_cache()
def get_settings():
    return settings
