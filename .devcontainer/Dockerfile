FROM mcr.microsoft.com/vscode/devcontainers/base:ubuntu-22.04

RUN apt-get update -y && \
    apt-get install -y software-properties-common && \
    add-apt-repository -y ppa:deadsnakes/ppa && \
    add-apt-repository -y ppa:ubuntugis/ppa -y && \
    apt-get update -y && \
    apt-get install -y --no-install-recommends \
        clang \
        libclang-dev \
        llvm \
        llvm-dev \
        build-essential \
        git \
        cmake \
        pkg-config \
        checkinstall \
        python3.10 \
        python3.10-dev \
        python3.10-venv \
        libsm6 \
        libxext6 \
        python3-pip \
        python3.9-distutils \
        python3-numpy \
        gdal-bin \
        libgdal-dev \
        libgeographic-dev \
        libboost-all-dev \
        libgtest-dev \
        libgtkmm-3.0-dev \
        libgstreamermm-1.0-dev \
        libbenchmark-dev \
        curl \
        wget \
        unzip \
        patchelf \
        libxml2 \
        libxml2-dev \
        libjpeg62 && \
    update-alternatives --install /usr/bin/python python /usr/bin/python3.10 1 && \
    update-alternatives --set python /usr/bin/python3.10 && \
    python -m pip install --upgrade setuptools pip distlib && \
    apt-get clean && \
    rm -rf /var/lib/apt/lists/*

# Install app dependencies

COPY requirements.txt ./requirements.txt

RUN apt update && apt install -y python3 python3-pip
RUN pip3 install -r ./requirements.txt --ignore-installed

#RUN pip3 install pytest


#COPY /dev/build-sqlite-icu.sh ./build-sqlite-icu.sh
#RUN chmod +x ./build-sqlite-icu.sh
#RUN ./build-sqlite-icu.sh

ENV LD_LIBRARY_PATH="/workspaces/prometeus-srv/build/bin" \
    ANDROMEDA_APP_DATA="/workspaces/prometeus-srv/runtime" \
    PYTHONPATH="/workspaces/prometeus-srv/app" \
    FLASK_APP="driver:create_app" \
    FLASK_RUN_HOST=0.0.0.0 \
    FLASK_RUN_PORT=8088


ARG USERNAME=vscode
RUN id -u ${USERNAME} &>/dev/null || useradd -m ${USERNAME}

RUN echo "kernel.yama.ptrace_scope = 0" > /etc/sysctl.d/99-ptrace.conf && \
    chmod 644 /etc/sysctl.d/99-ptrace.conf && \
    sysctl --system

CMD ["bash"]: