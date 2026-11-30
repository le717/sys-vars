from datetime import datetime
from pathlib import Path
from typing import Any
from warnings import deprecated

from ._core import SysVars


__all__ = ["get", "get_bool", "get_datetime", "get_float", "get_int", "get_json", "get_path"]


# Internal instance of class
__sys_vars = SysVars()


@deprecated("`sys_vars.get()` is deprecated. Switch to the class-based API.")
def get(key: str, /, *, default: Any = None) -> str:
    """Get a system variable value as a `str` value.

    The key resolution order is as follows:
    1. Known keys
    2. Specific directory
    3. System environment

    If the key is not found and a default value is specified, the default value will be used.
    Otherwise, `sys_vars.exceptions.SysVarNotFoundError` will be raised.

    This is the core method used by all other methods. See the specific method's docstring
    for any additional exceptions that could be raised.

    :param key - The system variable key.
    :param default - A default value is the key is not found.
    :return - The system variable value.
    """
    return __sys_vars.get(key, default=default)


@deprecated("`sys_vars.get_bool()` is deprecated. Switch to the class-based API.")
def get_bool(key: str, /, *, default: Any = None) -> bool:
    """Get a system variable as a `bool` object.

    See `get()` docstring for full details.
    """
    return __sys_vars.get_bool(key, default=default)


@deprecated("`sys_vars.get_datetime()` is deprecated. Switch to the class-based API.")
def get_datetime(key: str, /, *, default: Any = None) -> datetime:
    """Get a system variable as a `datetime.datetime` object.

    The datestring is parsed using `datetime.datetime.fromisoformat()`,
    and as such, expects ISO 8601 strings written using
    `date.isoformat()` or `datetime.isoformat()`.

    Raises `ValueError` if the data cannot be cast.

    See `get()` docstring for full details.
    """
    return __sys_vars.get_datetime(key, default=default)


@deprecated("`sys_vars.get_float()` is deprecated. Switch to the class-based API.")
def get_float(key: str, /, *, default: Any = None) -> float:
    """Get a system variable as a `float` value.

    Raises `ValueError` if the data cannot be cast.

    See `get()` docstring for full details.
    """
    return __sys_vars.get_float(key, default=default)


@deprecated("`sys_vars.get_int()` is deprecated. Switch to the class-based API.")
def get_int(key: str, /, *, default: Any = None) -> int:
    """Get a system variable as an `int` value.

    Raises `ValueError` if the data cannot be cast.

    See `get()` docstring for full details.
    """
    return __sys_vars.get_int(key, default=default)


@deprecated("`sys_vars.get_json()` is deprecated. Switch to the class-based API.")
def get_json(key: str, /, *, default: Any = None) -> dict[str, Any] | list[Any]:
    """Get a JSON string system variable as a `dict` object.

    Unlike the other methods whose names suggest the return data type
    of the system variable, this method refers to the type of data
    that is being retrieved. Because a raw JSON string is probably
    not too useful, the JSON string is automatically decoded into
    a Python dictionary or list for immediate consumption by the caller.
    This operates in a similar vein Flask's Request/Response `get_json()` method.

    Raises `json.JSONDecodeError` if the JSON data cannot be decoded.

    See `get()` docstring for full details.
    """
    return __sys_vars.get_json(key, default=default)


@deprecated("`sys_vars.get_path()` is deprecated. Switch to the class-based API.")
def get_path(key: str, /, *, default: Any = None) -> Path:
    """Get a file path string system variable as a `pathlib.Path` instance.

    See `get()` docstring for full details.
    """
    return __sys_vars.get_path(key, default=default)
