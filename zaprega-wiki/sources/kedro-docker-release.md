# Kedro-Docker 0.7.0 release notes

The [0.7.0 release](https://github.com/kedro-org/kedro-plugins/releases/tag/kedro-docker-0.7.0) adds `kedro docker build --pipelines` for selecting the pipelines an image runs. Its generated multi-stage Dockerfile installs dependencies from `uv.lock` with a `requirements.txt` fallback.

Used in [the Kedro guide](../knowledge/kedro/deployment.md#deployment-plugins). The evidence covers the documented example.
