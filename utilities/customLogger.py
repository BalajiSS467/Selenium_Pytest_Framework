import logging
import os

class LogGen:

    @staticmethod
    def loggen():
        # Project root directory
        project_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))

        # logs directory
        log_dir = os.path.join(project_dir, "logs")
        os.makedirs(log_dir, exist_ok=True)

        # log file path
        log_file = os.path.join(log_dir, "automation.log")

        # Create a named logger
        logger = logging.getLogger("automationLogger")
        logger.setLevel(logging.DEBUG)

        # Add handler only once
        if not logger.handlers:
            file_handler = logging.FileHandler(log_file, mode="a", encoding="utf-8")
            formatter = logging.Formatter(
                "%(asctime)s : %(levelname)s : %(message)s",
                datefmt="%m/%d/%Y %I:%M:%S %p"
            )
            file_handler.setFormatter(formatter)
            logger.addHandler(file_handler)

        return logger
