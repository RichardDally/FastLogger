import fastlog as logging
import time

# 1. Standard configuration works natively
logging.basicConfig(
    filename="app.log",
    console=True,
    level=logging.DEBUG,
    format="%(asctime)s | %(name)s | %(levelname)s | %(message)s"
)


logger = logging.getLogger("AuthService")

# 2. Lazy formatting works natively 
logger.info("User %s authenticated successfully.", "JaneDoe")
logger.debug("Latency: %d ms", 42)

# 3. No shutdown() required! 
# When the script finishes here, atexit automatically flushes the C++ async queue.