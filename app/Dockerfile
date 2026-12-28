# ABOUTME: Image of the practice service: base pinned by digest, no pip left inside, runs as a non-root user.
# ABOUTME: Built, signed and verified in release.yml; never deployed.
FROM python:3.15-alpine@sha256:13776e2caf0d34b5e76aedb7cec8682d4912b694e2cfda15ec7391124c1d211b
# Fixes often arrive before a rebuilt base image. Trade-off: package versions depend on the build date.
RUN apk upgrade --no-cache
WORKDIR /srv
COPY requirements.txt .
RUN pip install --no-cache-dir --requirement requirements.txt \
    && python -m pip uninstall --yes --root-user-action=ignore pip
COPY main.py store.py ./
USER 10001:10001
EXPOSE 8080
CMD ["python", "-m", "flask", "--app", "main", "run", "--host", "0.0.0.0", "--port", "8080"]
