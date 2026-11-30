FROM eclipse-temurin:21

RUN apt-get update && apt-get install -y \
    git \
    maven \
    python3 \
    python3-pip \
    curl \
    unzip

RUN pip3 install --break-system-packages \
    pandas \
    requests \
    gitpython \
    matplotlib \
    scipy

WORKDIR /lab

CMD ["/bin/bash"]