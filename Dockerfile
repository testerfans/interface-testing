# 使用 Python 3.12 作为基础镜像
FROM python:3.12-slim

# 设置工作目录为 /app
WORKDIR /app

# 安装 OpenSSH 客户端，以便能够使用 SSH
RUN apt-get update && \
    apt-get install -y openssh-client && \
    apt-get clean

# 将 requirements.txt 复制到镜像中，并安装依赖
COPY requirements.txt /app/
RUN pip3 install --no-cache-dir -r requirements.txt

# 复制当前项目代码到镜像中
COPY . /app

# 将 SSH 密钥复制到镜像中，并设置权限
COPY gitlab/id_rsa /root/.ssh/id_rsa
RUN chmod 600 /root/.ssh/id_rsa

# 将 GitLab 的主机添加到已知主机列表，避免交互提示
RUN ssh-keyscan -H git.edianzuno.cn >> /root/.ssh/known_hosts

# 设置环境变量，用于配置的选择, 默认是测试环境，可以在运行容器时通过 --env 设置不同环境
ENV ENVIRONMENT=test

# 运行容器时的入口点，执行 run.py 脚本
CMD ["python", "run.py"]
