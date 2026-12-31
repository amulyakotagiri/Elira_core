FROM apache/age:release_PG18_1.8.0

USER root

RUN apt-get update && \
    apt-get install -y --no-install-recommends \
        build-essential \
        git \
        ca-certificates \
        postgresql-server-dev-18 \
    && rm -rf /var/lib/apt/lists/*

WORKDIR /tmp

RUN git clone --branch v0.8.6 --depth 1 https://github.com/pgvector/pgvector.git && \
    cd pgvector && \
    make OPTFLAGS="" && \
    make install && \
    rm -rf /tmp/pgvector

USER postgres
