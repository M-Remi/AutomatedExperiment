FROM eclipse-temurin:21

# ==========================================
# SYSTEM PACKAGES
# ==========================================

RUN apt-get update && apt-get install -y \
    git \
    maven \
    python3 \
    python3-pip \
    curl \
    wget \
    unzip \
    nano \
    vim \
    procps \
    && rm -rf /var/lib/apt/lists/*

# ==========================================
# PYTHON LIBRARIES
# ==========================================

RUN pip3 install --break-system-packages \
    pandas \
    requests \
    gitpython \
    matplotlib \
    scipy \
    numpy

# ==========================================
# WORKING DIRECTORY
# ==========================================

WORKDIR /lab

# ==========================================
# DEFAULT SHELL
# ==========================================

CMD ["/bin/bash"]