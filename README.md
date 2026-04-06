# PyGitHub

[![PyPI](https://img.shields.io/pypi/v/PyGithub.svg)](https://pypi.org/project/PyGithub/)
![CI](https://github.com/PyGithub/PyGithub/workflows/CI/badge.svg)
[![Documentation](https://img.shields.io/badge/docs-stable-brightgreen.svg)](https://pygithub.readthedocs.io/en/stable/)
[![License](https://img.shields.io/badge/license-LGPL-blue.svg)](https://www.gnu.org/licenses/lgpl-3.0.html)

Python client for the [GitHub REST API](https://docs.github.com/en/rest). Manage repositories, users, organizations, and other resources from Python.

## Installation

```bash
pip install PyGithub
```

## Usage

```python
from github import Auth, Github

auth = Auth.Token("access_token")
g = Github(auth=auth)

for repo in g.get_user().get_repos():
    print(repo.name)

g.close()
```

For GitHub Enterprise Server, set `base_url` (for example `https://{hostname}/api/v3`).

## Documentation

[https://pygithub.readthedocs.io/en/stable/](https://pygithub.readthedocs.io/en/stable/introduction.html)

## Contributing

See [CONTRIBUTING.md](https://github.com/PyGithub/PyGithub/blob/main/CONTRIBUTING.md).
