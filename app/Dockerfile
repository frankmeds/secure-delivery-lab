# ABOUTME: Image of the practice service: base pinned by digest, no pip left inside, runs as a non-root user.
# ABOUTME: Built, signed and verified in release.yml; never deployed.
FROM python:3.14-alpine@sha256:9d944bbbe74e157fd2489f44c5217fdf29c5edde90a11f1a99626570ae0ce193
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
