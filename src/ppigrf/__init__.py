from .ppigrf import igrf, igrf_gc, get_inclination_declination

try:
    from importlib.metadata import version as _version, PackageNotFoundError
except ImportError:  # Python < 3.8 (requires-python is >=3.6)
    try:
        from importlib_metadata import version as _version, PackageNotFoundError
    except ImportError:
        _version, PackageNotFoundError = None, Exception

try:
    __version__ = _version("ppigrf") if _version else "unknown"
except PackageNotFoundError:  # e.g. running from a source checkout without installing
    __version__ = "unknown"
