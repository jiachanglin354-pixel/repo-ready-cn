# Contributing / 参与贡献

Thank you for helping make open-source maintenance more accessible. Issues and pull requests in Chinese or English are welcome.

感谢你帮助更多维护者顺利参与开源。我们欢迎中文或英文的议题与拉取请求。

## Before opening an issue

1. Search existing issues for the same request.
2. Include your operating system, Python version, command, and actual output.
3. Remove secrets and personal information from logs.

## Development setup

RepoReady CN uses only the Python standard library at runtime and in tests.

```bash
python -m unittest discover -s tests -v
```

To try the CLI without installing it:

```bash
PYTHONPATH=src python -m repo_ready_cn .
```

## Pull requests

- Keep each change focused and explain the user problem it solves.
- Add or update tests for behavior changes.
- Update README or CHANGELOG when users will notice the change.
- Keep checks transparent and avoid network access or hidden scoring.
- Confirm that tests pass before requesting review.

Small documentation fixes are welcome and do not require an issue first.

