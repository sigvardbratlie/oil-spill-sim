import logging

class Logger:
    def __init__(self, filepath):
        self._logger = logging.getLogger('solution_logger')
        self._logger.setLevel(logging.DEBUG)

        file_handler = logging.FileHandler(filepath, mode='w')
        console_handler = logging.StreamHandler()

        file_handler.setLevel(logging.DEBUG)  # Log all levels to the file
        console_handler.setLevel(logging.WARNING)  # Log only warnings and above to the console

        # Create formatters and add them to the handlers
        file_formatter = logging.Formatter('%(asctime)s - %(name)s - %(levelname)s - %(message)s')
        console_formatter = logging.Formatter('%(levelname)s - %(message)s')

        file_handler.setFormatter(file_formatter)
        console_handler.setFormatter(console_formatter)

        # Add handlers to the logger
        self._logger.addHandler(file_handler)
        self._logger.addHandler(console_handler)

    def debug(self, msg: str):
        self._logger.debug(msg)
    
    def info(self, msg: str):
        self._logger.info(msg)
    
    def warning(self, msg: str):
        self._logger.warning(msg)
    
    def error(self, msg: str):
        self._logger.error(msg)
    
    def critical(self, msg:str):
        self._logger.critical(msg)

if __name__ == '__main__':
    logger = Logger('logName.log')
    logger.debug('this is a debug message')
    logger.warning('oh my!')
