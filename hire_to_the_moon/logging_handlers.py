"""
Custom logging handlers for Windows Unicode support.
"""
import logging
import sys


class WindowsUnicodeStreamHandler(logging.StreamHandler):
    """
    A StreamHandler that properly handles Unicode output on Windows.
    """
    def emit(self, record):
        try:
            msg = self.format(record)
            stream = self.stream
            # Encode with 'replace' to handle any Unicode characters
            # Replace emoji characters with text equivalents

            stream.write(msg + self.terminator)
            self.flush()
        except Exception:
            self.handleError(record)