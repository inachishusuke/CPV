"""Shared error types for contract-boundary violations."""


class ContractError(Exception):
    """Base error for shared contract violations."""


class ContractViolationError(ContractError):
    """Raised when code crosses a frozen ownership boundary."""
