import os
import tempfile
import fastlog as logging

def test_logger_creation():
    logger = logging.getLogger("TestLogger")
    assert logger.name == "TestLogger"

def test_logging_to_file():
    with tempfile.TemporaryDirectory() as tmpdir:
        log_file = os.path.join(tmpdir, "test.log")
        
        # Setup fastlog with a file
        logging.basicConfig(
            filename=log_file,
            level=logging.DEBUG,
            format="%(name)s - %(levelname)s - %(message)s"
        )
        
        logger = logging.getLogger("FileLogger")
        logger.info("Hello world %d", 42)
        logger.debug("Debug message")
        logger.warning("Warning message")
        
        # Flush the underlying C++ loggers to ensure disk write
        for cpp_logger in logging._cpp_loggers.values():
            cpp_logger.flush()
            
        assert os.path.exists(log_file)
        
        with open(log_file, "r") as f:
            lines = f.read().splitlines()
            
        assert len(lines) == 3
        
        # Note: spdlog converts levels slightly differently by default in patterns,
        # usually info, debug, warning, error, critical in lowercase.
        assert "FileLogger" in lines[0]
        assert "Hello world 42" in lines[0]
        
        assert "Debug message" in lines[1]
        assert "Warning message" in lines[2]

def test_log_level_filtering():
    with tempfile.TemporaryDirectory() as tmpdir:
        log_file = os.path.join(tmpdir, "level_test.log")
        
        # Set level to ERROR (40)
        logging.basicConfig(
            filename=log_file,
            level=logging.ERROR,
            format="%(message)s"
        )
        
        logger = logging.getLogger("LevelLogger")
        logger.debug("Should not appear")
        logger.info("Should not appear")
        logger.warning("Should not appear")
        logger.error("Should appear")
        logger.critical("Should also appear")
        
        for cpp_logger in logging._cpp_loggers.values():
            cpp_logger.flush()
            
        with open(log_file, "r") as f:
            lines = f.read().splitlines()
            
        assert len(lines) == 2
        assert "Should appear" == lines[0].strip()
        assert "Should also appear" == lines[1].strip()
