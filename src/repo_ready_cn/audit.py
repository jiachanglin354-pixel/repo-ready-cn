"""Repository health checks used by the CLI and Python API."""

from __future__ import annotations

from dataclasses import asdict, dataclass
from pathlib import Path
from typing import Callable, Iterable


@dataclass(frozen=True)
class CheckResult:
    key: str
    label_en: str
    label_zh: str
    weight: int
    passed: bool
    evidence: str
    suggestion_en: str
    suggestion_zh: str

    def to_dict(self) -> dict[str, object]:
        return asdict(self)


@dataclass(frozen=True)
class AuditResult:
    repository: str
    score: int
    maximum_score: int
    checks: tuple[CheckResult, ...]

    @property
    def passed_checks(self) -> int:
        return sum(check.passed for check in self.checks)

    @property
    def total_checks(self) -> int:
        return len(self.checks)

    def to_dict(self) -> dict[str, object]:
        return {
            "repository": self.repository,
            "score": self.score,
            "maximum_score": self.maximum_score,
            "passed_checks": self.passed_checks,
            "total_checks": self.total_checks,
            "checks": [check.to_dict() for check in self.checks],
        }


def _first_existing(root: Path, candidates: Iterable[str]) -> Path | None:
    for candidate in candidates:
        path = root / candidate
        if path.is_file():
            return path
    return None


def _any_matching(root: Path, patterns: Iterable[str]) -> Path | None:
    for pattern in patterns:
        for path in sorted(root.glob(pattern)):
            if path.is_file():
                return path
    return None


def _nonempty(path: Path | None, minimum_bytes: int = 1) -> bool:
    try:
        return bool(path and path.stat().st_size >= minimum_bytes)
    except OSError:
        return False


def _relative(root: Path, path: Path | None) -> str:
    return str(path.relative_to(root)).replace("\\", "/") if path else "not found"


def audit_repository(repository: str | Path) -> AuditResult:
    root = Path(repository).expanduser().resolve()
    if not root.is_dir():
        raise ValueError(f"Repository directory does not exist: {root}")

    readme = _first_existing(root, ("README.md", "README.rst", "README.txt", "README"))
    license_file = _first_existing(root, ("LICENSE", "LICENSE.md", "LICENSE.txt", "COPYING"))
    contributing = _first_existing(root, ("CONTRIBUTING.md", ".github/CONTRIBUTING.md"))
    conduct = _first_existing(root, ("CODE_OF_CONDUCT.md", ".github/CODE_OF_CONDUCT.md"))
    security = _first_existing(root, ("SECURITY.md", ".github/SECURITY.md"))
    changelog = _first_existing(root, ("CHANGELOG.md", "HISTORY.md", "CHANGES.md"))
    ci = _any_matching(root, (".github/workflows/*.yml", ".github/workflows/*.yaml", ".gitlab-ci.yml"))
    issue_template = _any_matching(root, (".github/ISSUE_TEMPLATE/*",))
    pr_template = _first_existing(root, (".github/PULL_REQUEST_TEMPLATE.md", "PULL_REQUEST_TEMPLATE.md"))
    tests = _any_matching(root, ("tests/test_*.py", "test_*.py", "**/*.test.js", "**/*.spec.ts"))
    package = _first_existing(root, ("pyproject.toml", "package.json", "Cargo.toml", "go.mod"))

    specifications: tuple[
        tuple[str, str, str, int, Callable[[], tuple[bool, str]], str, str], ...
    ] = (
        (
            "readme",
            "Substantial README",
            "完整的 README",
            20,
            lambda: (_nonempty(readme, 300), _relative(root, readme)),
            "Add a README with purpose, installation, usage, and support details.",
            "添加包含项目用途、安装、使用方法和支持渠道的 README。",
        ),
        (
            "license",
            "Open-source license",
            "开源许可证",
            15,
            lambda: (_nonempty(license_file, 100), _relative(root, license_file)),
            "Choose an OSI-approved license and add it to the repository root.",
            "选择 OSI 批准的许可证并放到仓库根目录。",
        ),
        (
            "contributing",
            "Contribution guide",
            "贡献指南",
            10,
            lambda: (_nonempty(contributing, 150), _relative(root, contributing)),
            "Explain setup, tests, style, and the pull-request process.",
            "说明开发环境、测试、代码风格和拉取请求流程。",
        ),
        (
            "code_of_conduct",
            "Code of conduct",
            "行为准则",
            8,
            lambda: (_nonempty(conduct, 150), _relative(root, conduct)),
            "Publish community behavior and enforcement expectations.",
            "发布社区行为规范及执行方式。",
        ),
        (
            "security",
            "Security policy",
            "安全策略",
            8,
            lambda: (_nonempty(security, 120), _relative(root, security)),
            "Document supported versions and private vulnerability reporting.",
            "说明受支持版本和私下报告漏洞的方式。",
        ),
        (
            "changelog",
            "Changelog",
            "变更日志",
            5,
            lambda: (_nonempty(changelog, 80), _relative(root, changelog)),
            "Track user-visible changes by release.",
            "按版本记录用户可见的变更。",
        ),
        (
            "continuous_integration",
            "Continuous integration",
            "持续集成",
            10,
            lambda: (ci is not None, _relative(root, ci)),
            "Run tests automatically for pushes and pull requests.",
            "在推送和拉取请求时自动运行测试。",
        ),
        (
            "issue_templates",
            "Issue templates",
            "议题模板",
            5,
            lambda: (issue_template is not None, _relative(root, issue_template)),
            "Add structured bug and feature request templates.",
            "添加结构化的错误报告和功能建议模板。",
        ),
        (
            "pull_request_template",
            "Pull request template",
            "拉取请求模板",
            5,
            lambda: (_nonempty(pr_template, 80), _relative(root, pr_template)),
            "Add a review checklist for contributors.",
            "为贡献者添加代码审查清单。",
        ),
        (
            "tests",
            "Automated tests",
            "自动化测试",
            9,
            lambda: (tests is not None, _relative(root, tests)),
            "Add automated tests covering the core behavior.",
            "添加覆盖核心行为的自动化测试。",
        ),
        (
            "package_metadata",
            "Package metadata",
            "项目元数据",
            5,
            lambda: (package is not None, _relative(root, package)),
            "Add standard metadata for your language ecosystem.",
            "添加对应编程语言生态的标准项目元数据。",
        ),
    )

    results: list[CheckResult] = []
    for key, label_en, label_zh, weight, probe, suggestion_en, suggestion_zh in specifications:
        passed, evidence = probe()
        results.append(
            CheckResult(
                key=key,
                label_en=label_en,
                label_zh=label_zh,
                weight=weight,
                passed=passed,
                evidence=evidence,
                suggestion_en=suggestion_en,
                suggestion_zh=suggestion_zh,
            )
        )

    score = sum(check.weight for check in results if check.passed)
    maximum = sum(check.weight for check in results)
    return AuditResult(str(root), score, maximum, tuple(results))

