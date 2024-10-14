import os
import read_config as readConfig
import logging
from datetime import datetime
import threading
from utils import report

report = report.Report()


class Log:
    def __init__(self):
        self.pro_dir = readConfig.pro_dir
        self.report_path = report.get_report_path()
        config = readConfig.ReadConfig()  # 实例化 ReadConfig
        self.log_enabled = str(config.get_log_on_off()).lower()  # 从配置获取日志开关
        self.logger = self._setup_logger() if self.log_enabled else None

    def _setup_logger(self):
        logger = logging.getLogger(__name__)
        logger.setLevel(logging.INFO)
        handler = logging.FileHandler(os.path.join(self.report_path, f"{datetime.now().strftime('%Y-%m-%d %H-%M-%S')}.log"))
        formatter = logging.Formatter('%(asctime)s - %(name)s - %(levelname)s - %(message)s')
        handler.setFormatter(formatter)
        logger.addHandler(handler)
        return logger

    def get_logger(self) -> logging.Logger:
        """Return the logger instance or a no-op logger."""
        if self.log_enabled:
            return self.logger
        else:
            # 返回一个空的logger，避免AttributeError
            return self._create_noop_logger()

    def _create_noop_logger(self):
        """创建一个不执行任何操作的logger"""
        class NoOpLogger:
            def info(self, msg, *args, **kwargs): pass
            def debug(self, msg, *args, **kwargs): pass
            def warning(self, msg, *args, **kwargs): pass
            def error(self, msg, *args, **kwargs): pass
            def critical(self, msg, *args, **kwargs): pass
            def exception(self, msg, *args, **kwargs): pass
        return NoOpLogger()

    def build_start_line(self, case_no: str):
        """Log the start of a test cases."""
        if self.log_enabled:
            self.logger.info(f"{case_no} 开始")

    def build_end_line(self, case_no: str):
        """Log the end of a test cases."""
        if self.log_enabled:
            self.logger.info(f"{case_no} 结束")

    def build_case_line(self, case_name: str, status: str, duration: float):
        """Log a test cases result."""
        if self.log_enabled:
            self.logger.info(f"{case_name} {status} {duration:.2f} 秒")

    def build_case_skipped(self, case_name: str, status: str):
        """Log a test cases result."""
        if self.log_enabled:
            self.logger.info(f"{case_name} {status}")


class MyLog:
    _log = None
    _mutex = threading.Lock()

    @staticmethod
    def get_log() -> Log:
        """Get the singleton Log instance."""
        if MyLog._log is None:
            with MyLog._mutex:
                if MyLog._log is None:  # Double-checked locking
                    MyLog._log = Log()
        return MyLog._log


if __name__ == "__main__":
    logger = MyLog.get_log().get_logger()
    if logger:
        logger.debug("Test debug message.")
        logger.info("Test info message.")
        logger.warning("Test warning message.")
        logger.error("error")
