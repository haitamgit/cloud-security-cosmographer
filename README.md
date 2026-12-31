# Cloud Security Cosmographer

[Objectif et contribution](https://haitamgit.github.io/cybersecurity-learning-portfolio/01-Laboratoires/Cloud-Security/Contribution.html) · [Résultats et figures](https://haitamgit.github.io/cybersecurity-learning-portfolio/01-Laboratoires/Cloud-Security/index.html) · [Rapport PDF](https://haitamgit.github.io/cybersecurity-learning-portfolio/01-Laboratoires/Cloud-Security/Rapport.pdf)

Audit a synthetic AWS inventory and compare ten configuration controls.

## Run locally

Requires Python 3.12 or later. No Python dependencies are required.
Run **python app.py** from this repository and open <http://127.0.0.1:8103>.
Stop the foreground server with Ctrl+C. Run **python -m unittest -v** to test.

## Architecture

~~~mermaid
flowchart LR
    Browser -->|localhost HTTP| App[Python application]
    App --> View[HTML or export]
    App --> Core[Rules, fixtures or static content]
~~~

Built with Codex assistance. See [the user and developer guide](GUIDE.md) and [LICENSE](LICENSE).

## Local demonstration

![Local application screenshot](docs/interface.png)
