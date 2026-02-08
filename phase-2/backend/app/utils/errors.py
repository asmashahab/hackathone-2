"""Custom exception classes for API error handling."""

from fastapi import HTTPException
from typing import Optional, Dict, Any


class APIException(HTTPException):
    """Base API exception with structured error response."""

    def __init__(
        self,
        status_code: int,
        code: str,
        message: str,
        details: Optional[Dict[str, Any]] = None
    ):
        """
        Initialize API exception.

        Args:
            status_code: HTTP status code
            code: Error code identifier
            message: Human-readable error message
            details: Optional additional error details
        """
        super().__init__(
            status_code=status_code,
            detail={
                "error": {
                    "code": code,
                    "message": message,
                    "details": details or {}
                }
            }
        )


class ValidationError(APIException):
    """Validation error (400)."""

    def __init__(self, message: str, field: Optional[str] = None):
        """
        Initialize validation error.

        Args:
            message: Error message
            field: Optional field name that failed validation
        """
        super().__init__(
            status_code=400,
            code="VALIDATION_ERROR",
            message=message,
            details={"field": field} if field else {}
        )


class UnauthorizedError(APIException):
    """Unauthorized error (401)."""

    def __init__(self, message: str = "Authentication required"):
        """
        Initialize unauthorized error.

        Args:
            message: Error message
        """
        super().__init__(
            status_code=401,
            code="UNAUTHORIZED",
            message=message
        )


class ForbiddenError(APIException):
    """Forbidden error (403)."""

    def __init__(self, reason: str = "access_denied"):
        """
        Initialize forbidden error.

        Args:
            reason: Reason for access denial
        """
        super().__init__(
            status_code=403,
            code="FORBIDDEN",
            message="Access denied",
            details={"reason": reason}
        )


class NotFoundError(APIException):
    """Not found error (404)."""

    def __init__(self, resource: str, resource_id: Any = None):
        """
        Initialize not found error.

        Args:
            resource: Resource type that was not found
            resource_id: Optional resource identifier
        """
        super().__init__(
            status_code=404,
            code="NOT_FOUND",
            message=f"{resource} not found",
            details={"resource_id": str(resource_id)} if resource_id else {}
        )


class ConflictError(APIException):
    """Conflict error (409)."""

    def __init__(self, message: str, field: Optional[str] = None):
        """
        Initialize conflict error.

        Args:
            message: Error message
            field: Optional field that caused the conflict
        """
        super().__init__(
            status_code=409,
            code="CONFLICT",
            message=message,
            details={"field": field} if field else {}
        )


class InternalServerError(APIException):
    """Internal server error (500)."""

    def __init__(self, message: str = "An internal server error occurred"):
        """
        Initialize internal server error.

        Args:
            message: Error message
        """
        super().__init__(
            status_code=500,
            code="INTERNAL_SERVER_ERROR",
            message=message
        )
