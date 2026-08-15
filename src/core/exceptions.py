class IngestionBaseException(Exception):
    def __init__(self, message: str, context: dict = None):
        super().__init__(message)
        self.message = message
        self.context = context or {}


class DOMDriftDetectedException(IngestionBaseException):
    pass


class ProxyRotationException(IngestionBaseException):
    pass


class SchemaValidationException(IngestionBaseException):
    pass
