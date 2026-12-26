# Every command-line language of the tutorial in one image. Versions are printed in docs/11-setup.md.
FROM julia:1.11.6-bookworm AS julia

FROM ubuntu:24.04
RUN apt-get update && DEBIAN_FRONTEND=noninteractive apt-get install -y --no-install-recommends \
      ca-certificates curl git jq \
      python3 python3-pip python3-venv \
      openjdk-21-jdk-headless nodejs swi-prolog-nox shellcheck \
      tidy libxml2-utils cmark-gfm yamllint \
      texlive-latex-base texlive-latex-recommended poppler-utils \
      postgresql-client \
 && rm -rf /var/lib/apt/lists/*
COPY --from=julia /usr/local/julia /usr/local/julia
RUN ln -s /usr/local/julia/bin/julia /usr/local/bin/julia
RUN python3 -m venv /opt/venv && /opt/venv/bin/pip install --no-cache-dir \
      rdflib==7.6.0 PyYAML==6.0.2 neo4j==5.28.1 ruff==0.8.4 csvkit==2.0.1
ENV PATH=/opt/venv/bin:$PATH LANG=C.UTF-8 PGPASSWORD=tutorial-pw PAGER=cat \
    GIT_CONFIG_COUNT=2 GIT_CONFIG_KEY_0=init.defaultBranch GIT_CONFIG_VALUE_0=main \
    GIT_CONFIG_KEY_1=advice.detachedHead GIT_CONFIG_VALUE_1=false
WORKDIR /work
CMD ["sleep", "infinity"]
