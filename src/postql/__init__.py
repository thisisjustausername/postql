from importlib.metadata import PackageNotFoundError, version

from ._internal.credentials import Credentials
from ._internal.db_operation_types import ANSWER_TYPE, ORDER
from ._internal.response import Message, Response, Status
from ._internal.result import Result
from .database import DB
from .pool import close_cursor, close_pool, create_pool, get_cursor

try:
    __version__ = version("postql")
except PackageNotFoundError:
    __version__ = "0.1.1"

__all__ = [
    "ANSWER_TYPE",
    "DB",
    "ORDER",
    "Credentials",
    "Message",
    "Response",
    "Result",
    "Status",
    "__version__",
    "close_cursor",
    "close_pool",
    "create_pool",
    "get_cursor",
]
