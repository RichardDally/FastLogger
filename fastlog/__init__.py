import logging
from . import fastlog_core
from .__version__ import __version__
import atexit

DEBUG = logging.DEBUG
INFO = logging.INFO
WARNING = logging.WARNING
ERROR = logging.ERROR
CRITICAL = logging.CRITICAL

_cpp_loggers = {}

# Map Python logging tokens to spdlog tokens
_FORMAT_MAP = {
    "%(asctime)s": "%Y-%m-%d %H:%M:%S,%e", # Time with milliseconds
    "%(name)s": "%n",                      # Logger name
    "%(levelname)s": "%l",                 # Log level (info, warning, etc.)
    "%(message)s": "%v",                   # The actual log message
    "%(thread)d": "%t",                    # Thread ID
    "%(process)d": "%P",                   # Process ID
}

_config = {
    "filename": "",
    "filemode": "a",
    "level": WARNING,
    "format": "%(message)s", # Default if basicConfig doesn't provide one
    "console": False
}

def _translate_format(py_format: str) -> str:
    """Replaces Python format tokens with spdlog equivalents."""
    spdlog_format = py_format
    for py_token, spd_token in _FORMAT_MAP.items():
        spdlog_format = spdlog_format.replace(py_token, spd_token)
    return spdlog_format

def basicConfig(**kwargs):
    global _config
    
    if "filename" in kwargs:
        _config["filename"] = kwargs["filename"]
    if "filemode" in kwargs:
        _config["filemode"] = kwargs["filemode"].lower()
    if "level" in kwargs:
        _config["level"] = kwargs["level"]
    if "format" in kwargs:
        _config["format"] = _translate_format(kwargs["format"])
    if "console" in kwargs:
        _config["console"] = kwargs["console"]

    # Update existing loggers with new level and format
    for logger in _cpp_loggers.values():
        logger.set_level(_config["level"])
        logger.set_pattern(_config["format"])

def _get_cpp_logger(name):
    if name not in _cpp_loggers:
        truncate = (_config["filemode"] == 'w')
        logger = fastlog_core.Logger(
            name, 
            _config["filename"], 
            truncate, 
            _config["level"],
            _config["console"]
        )
        logger.set_pattern(_config["format"])
        _cpp_loggers[name] = logger
    return _cpp_loggers[name]

class FastDropInLogger(logging.Logger):
    def isEnabledFor(self, level):
        return level >= _config["level"]

    def getEffectiveLevel(self):
        return _config["level"]

    def _log(self, level, msg, args, exc_info=None, extra=None, stack_info=False, stacklevel=1):
        if level < _config["level"]:
            return

        if args:
            try:
                msg = msg % args
            except TypeError:
                pass
        
        msg_str = str(msg)

        if exc_info:
            import traceback
            msg_str += "\n" + "".join(traceback.format_exc())

        cpp_logger = _get_cpp_logger(self.name)
        cpp_logger.log(level, msg_str)

logging.setLoggerClass(FastDropInLogger)

def getLogger(name=None):
    return logging.getLogger(name)

def _shutdown():
    """Automatically triggered when the Python process exits."""
    for logger in _cpp_loggers.values():
        logger.flush()

# Register the shutdown function to run automatically
atexit.register(_shutdown)