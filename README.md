# taskrunner

Simple in-process task queue with retries and error handling. Zero dependencies.

## Install

```bash
pip install -e .
```

## Usage

```python
from taskrunner import TaskRunner

runner = TaskRunner(retries=3, delay=1.0)
runner.add(fetch_users, name='Fetch users')
runner.add(process_data, name='Process data')
runner.add(send_email, name='Send report')

results = runner.run()
```

```
  [1/3] Fetch users ✓ (2 attempts)
  [2/3] Process data ✓
  [3/3] Send report ✓

  Done: 3 passed, 0 failed
```

## Options

| Option | Default | Description |
|--------|---------|-------------|
| `retries` | `0` | Number of retry attempts on failure |
| `delay` | `1.0` | Seconds between retries |
| `verbose` | `True` | Print progress to stdout |

## TaskResult

Each task returns a `TaskResult` with:

```python
result.name       # task label
result.success    # True/False
result.result     # return value (on success)
result.error      # error message (on failure)
result.attempts   # number of attempts
result.duration   # execution time in seconds
```

## License

MIT
