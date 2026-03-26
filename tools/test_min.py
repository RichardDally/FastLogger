import fastlog as logging
logging.basicConfig(filename="app.log", level=logging.DEBUG)
logger = logging.getLogger("test")
logger.info("This should show up")
