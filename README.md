# RepoReady CN

[![CI](https://github.com/jiachanglin354-pixel/repo-ready-cn/actions/workflows/ci.yml/badge.svg)](https://github.com/jiachanglin354-pixel/repo-ready-cn/actions/workflows/ci.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

RepoReady CN is a small, dependency-free command-line tool that checks whether a code repository is ready to welcome open-source users and contributors. It reports a score out of 100 and gives practical guidance in Chinese or English.

RepoReady CN 是一个无第三方运行时依赖的命令行工具，用来检查代码仓库是否具备迎接开源用户和贡献者的基础条件。它会给出 100 分制评分，并以中文或英文提供可执行的改进建议。

## Why this project exists / 为什么做这个项目

New maintainers often publish code before adding the community and maintenance files that make collaboration safe and predictable. RepoReady CN turns those expectations into an explainable local audit. It is intentionally simple: checks are visible in the source, results work offline, and JSON output can be used in CI.

许多新维护者发布代码时，会遗漏许可证、贡献指南、安全策略和自动化测试等关键内容。RepoReady CN 把这些要求转化为可解释的本地检查，支持离线运行，也可以输出 JSON 接入持续集成。

## Checks

- A substantial README and an open-source license
- Contribution, conduct, security, and changelog documents
- Continuous integration and automated tests
- Issue and pull request templates
- Standard package metadata

## Quick start / 快速开始

Python 3.9 or newer is required.

```bash
python -m pip install -e .
repo-ready /path/to/repository
```

Run directly from a checkout without installing:

```bash
PYTHONPATH=src python -m repo_ready_cn .
```

On PowerShell:

```powershell
$env:PYTHONPATH = "src"
python -m repo_ready_cn .
```

## Examples

Chinese report (default):

```bash
repo-ready . --lang zh
```

English report that fails CI below 80:

```bash
repo-ready . --lang en --fail-below 80
```

Machine-readable output:

```bash
repo-ready . --format json
```

## GitHub Action

Any public repository can run RepoReady CN without installing a package:

```yaml
name: Repository readiness

on:
  pull_request:
  push:

jobs:
  audit:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: jiachanglin354-pixel/repo-ready-cn@v0.1.0
        with:
          language: en
          fail-below: "80"
```

The action runs locally inside GitHub Actions. It does not upload repository contents to another service.

## Scoring philosophy

The score measures repository readiness, not project quality, security, popularity, or eligibility for any funding program. A perfect score means the expected files and automation are present; maintainers must still keep their contents accurate and respond to their community.

评分只表示仓库的开源协作准备度，不代表项目质量、安全性、流行度，也不代表符合任何资助计划的资格。满分说明基础文件和自动化已就绪，但维护者仍需持续更新内容并回应社区。

## Development

```bash
python -m unittest discover -s tests -v
```

See [CONTRIBUTING.md](CONTRIBUTING.md) for the contribution workflow, [SECURITY.md](SECURITY.md) for vulnerability reporting, and [CHANGELOG.md](CHANGELOG.md) for release notes.

## License

MIT. See [LICENSE](LICENSE).
