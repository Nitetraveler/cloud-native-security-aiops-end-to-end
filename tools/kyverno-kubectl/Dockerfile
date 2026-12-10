FROM python:3.12-alpine3.23

RUN apk add --no-cache bash ca-certificates \
    && apk upgrade --no-cache

COPY --chmod=755 kubectl /usr/local/bin/kubectl

RUN mkdir -p /opt/bitnami/kubectl/bin \
    && ln -s /usr/local/bin/kubectl /opt/bitnami/kubectl/bin/kubectl

ENV HOME=/tmp

USER 1001:1001

ENTRYPOINT ["kubectl"]
