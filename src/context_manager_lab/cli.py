from __future__ import annotations

import argparse
from contextlib import ExitStack, contextmanager, suppress
from typing import Iterator


class TraceContext:
    def __init__(self, label: str, suppress_errors: bool = False) -> None:
        self.label = label
        self.suppress_errors = suppress_errors

    def __enter__(self) -> str:
        print(f"enter: {self.label}")
        return self.label

    def __exit__(self, exc_type, exc_value, traceback) -> bool:
        name = exc_type.__name__ if exc_type else "none"
        print(f"exit: {self.label} (exception={name})")
        return self.suppress_errors and exc_type is ValueError


@contextmanager
def traced(label: str) -> Iterator[str]:
    print(f"generator enter: {label}")
    try:
        yield label
    finally:
        print(f"generator exit: {label}")


def run_examples() -> None:
    print("1) Class-based context manager")
    with TraceContext("normal block") as value:
        print(f"inside: {value}")

    print("\n2) Exception propagation")
    try:
        with TraceContext("does not suppress"):
            raise ValueError("example exception")
    except ValueError as exc:
        print(f"caught outside: {exc}")

    print("\n3) Explicit exception suppression")
    with TraceContext("suppresses ValueError", suppress_errors=True):
        raise ValueError("suppressed example")
    print("execution continued after the with block")

    print("\n4) contextlib.contextmanager")
    with traced("generator-based block") as value:
        print(f"inside: {value}")

    print("\n5) ExitStack cleanup order")
    with ExitStack() as stack:
        stack.callback(print, "cleanup A")
        stack.callback(print, "cleanup B")
        print("inside ExitStack")
    print("ExitStack closed")


def main() -> int:
    argparse.ArgumentParser(description="Explore Python context manager entry, exit, and cleanup rules.").parse_args()
    run_examples()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
