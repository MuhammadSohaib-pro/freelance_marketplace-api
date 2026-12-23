#  User related exceptions

class AppException(Exception):
    status_code = 500
    detail = "Internal server error"
    headers: dict | None = None

class UserAlreadyExistsException(AppException):
    status_code = 409
    detail = "Email already registered"

class InvalidCredentialsException(AppException):
    status_code = 401
    detail = "Invalid email or password"
    headers = {"WWW-Authenticate": "Bearer"}

class UnAuthorizedException(AppException):
    status_code = 401
    detail = "Invalid token"
    headers = {"WWW-Authenticate": "Bearer"}

class ForbiddenException(AppException):
    status_code = 403
    detail = "You do not have permission to perform this action"

#  Job related exceptions

class JobNotFoundException(AppException):
    status_code = 404
    detail = "Job not found"

class JobNotEditableException(AppException):
    status_code = 409
    detail = "Job is no longer open for editing"

class JobNotInProgressException(AppException):
    status_code = 409
    detail = "Job is not in progress"

class ProposalNotFoundException(AppException):
    status_code = 404
    detail = "Proposal not found"

class ProposalAlreadyExistsException(AppException):
    status_code = 409
    detail = "Proposal already exists"

class JobNotOpenException(AppException):
    status_code = 409
    detail = "Job is not open for proposals"

class ProposalNotPendingException(AppException):
    status_code = 409
    detail = "Proposal is no longer at the pending state"

class JobNotCompletedException(AppException):
    status_code = 409
    detail = "Job is not completed"

class ReviewAlreadyExistsException(AppException):
    status_code = 409
    detail = "Review already exists"

class ReviewNotFoundException(AppException):
    status_code = 404
    detail = "Review not found"
