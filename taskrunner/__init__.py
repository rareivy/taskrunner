"""
taskrunner — Simple in-process task queue with retries and error handling.

Usage:
    from taskrunner import TaskRunner

    runner = TaskRunner(retries=3)
    runner.add(lambda: print('Task 1'))
    runner.add(lambda: print('Task 2'))
    results = runner.run()
"""

import time
import traceback
from dataclasses import dataclass, field
from typing import Callable, Any


@dataclass
class TaskResult:
    """Result of a single task execution."""
    name: str
    success: bool
    result: Any = None
    error: str = None
    attempts: int = 1
    duration: float = 0.0


class TaskRunner:
    """Run a queue of tasks sequentially with configurable retries."""

    def __init__(self, retries=0, delay=1.0, verbose=True):
        """
        Args:
            retries: Number of retry attempts on failure (0 = no retries)
            delay: Seconds to wait between retries
            verbose: Print progress to stdout
        """
        self.retries = retries
        self.delay = delay
        self.verbose = verbose
        self._tasks = []

    def add(self, fn, name=None):
        """Add a task to the queue.

        Args:
            fn: Callable to execute
            name: Optional label for logging (defaults to function name)
        """
        label = name or getattr(fn, '__name__', f'task_{len(self._tasks) + 1}')
        self._tasks.append((label, fn))
        return self

    def run(self):
        """Execute all tasks in order. Returns list of TaskResult."""
        results = []
        total = len(self._tasks)

        for i, (name, fn) in enumerate(self._tasks):
            if self.verbose:
                print(f'  [{i + 1}/{total}] {name}', end='', flush=True)

            result = self._execute(name, fn)
            results.append(result)

            if self.verbose:
                status = '✓' if result.success else '✗'
                info = f' ({result.attempts} attempts)' if result.attempts > 1 else ''
                print(f' {status}{info}')

        passed = sum(1 for r in results if r.success)
        failed = total - passed

        if self.verbose:
            print(f'\n  Done: {passed} passed, {failed} failed')

        return results

    def _execute(self, name, fn):
        """Run a single task with retries."""
        attempts = 0
        max_attempts = 1 + self.retries

        while attempts < max_attempts:
            attempts += 1
            start = time.monotonic()

            try:
                result = fn()
                elapsed = time.monotonic() - start
                return TaskResult(
                    name=name,
                    success=True,
                    result=result,
                    attempts=attempts,
                    duration=elapsed,
                )
            except Exception as e:
                elapsed = time.monotonic() - start

                if attempts < max_attempts:
                    time.sleep(self.delay)
                else:
                    return TaskResult(
                        name=name,
                        success=False,
                        error=str(e),
                        attempts=attempts,
                        duration=elapsed,
                    )
