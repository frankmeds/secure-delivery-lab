#!/usr/bin/env bash
# ABOUTME: Signs an image digest with the workflow's identity, or checks who signed it; cosign runs in a container.
# ABOUTME: Keyless: signing needs id-token: write, and the public transparency log records each signature.
set -euo pipefail

readonly cosign="ghcr.io/sigstore/cosign/cosign:v3.1.7@sha256:14c59b6bf8c81a92558aef3628978860e0ca4997797cff8d1bb363d61266134d"
readonly signer="https://github.com/frankmeds/secure-delivery-lab/.github/workflows/release.yml@refs/heads/main"
readonly issuer="https://token.actions.githubusercontent.com"

help() { echo "Usage: ${0##*/} sign|verify IMAGE@sha256:DIGEST"; }

if [[ $# -ne 2 || ! "${2}" =~ ^[a-z0-9./_:-]+@sha256:[0-9a-f]{64}$ ]]; then
    help >&2
    exit 2
fi
readonly action="${1}" image="${2}"

options=(--rm --user "$(id -u):$(id -g)" --tmpfs /tmp:mode=1777 --env HOME=/tmp)
# On a laptop the login may sit in a helper that the container can't run: verify a public image without it.
if [[ "${GITHUB_ACTIONS:-}" == "true" ]]; then
    options+=(--volume "${HOME}/.docker/config.json:/docker/config.json:ro" --env DOCKER_CONFIG=/docker)
fi

case "${action}" in
    sign)
        docker run "${options[@]}" --env ACTIONS_ID_TOKEN_REQUEST_URL --env ACTIONS_ID_TOKEN_REQUEST_TOKEN \
            "${cosign}" sign --yes "${image}"
        ;;
    verify)
        docker run "${options[@]}" "${cosign}" verify \
            --certificate-identity "${signer}" --certificate-oidc-issuer "${issuer}" "${image}"
        ;;
    *)
        help >&2
        exit 2
        ;;
esac
