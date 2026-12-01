# Hadoop 2.7.7 + Sqoop 1.4.7 toolbox (optional; the dashboard does not depend on it).
# Build:  docker build -t hadoop-sqoop hadoop-sqoop/
FROM eclipse-temurin:8-jdk-jammy

ENV HADOOP_VERSION=2.7.7 \
    SQOOP_VERSION=1.4.7 \
    JAVA_HOME=/opt/java/openjdk \
    HADOOP_HOME=/opt/hadoop \
    HADOOP_COMMON_HOME=/opt/hadoop \
    HADOOP_CONF_DIR=/opt/hadoop/etc/hadoop \
    SQOOP_HOME=/opt/sqoop

ENV PATH=$PATH:$HADOOP_HOME/bin:$HADOOP_HOME/sbin:$SQOOP_HOME/bin

RUN apt-get update && apt-get install -y --no-install-recommends \
        wget \
        curl \
        tar \
        procps \
        netcat-openbsd \
    && rm -rf /var/lib/apt/lists/*

RUN curl -fL --retry 5 --retry-all-errors --connect-timeout 30 \
        https://archive.apache.org/dist/hadoop/common/hadoop-2.7.7/hadoop-2.7.7.tar.gz \
        -o /tmp/hadoop.tar.gz \
    && tar -xzf /tmp/hadoop.tar.gz -C /opt \
    && mv /opt/hadoop-2.7.7 /opt/hadoop \
    && rm /tmp/hadoop.tar.gz

RUN curl -fL --retry 5 --retry-all-errors --connect-timeout 30 \
        https://archive.apache.org/dist/sqoop/1.4.7/sqoop-1.4.7.bin__hadoop-2.6.0.tar.gz \
        -o /tmp/sqoop.tar.gz \
    && tar -xzf /tmp/sqoop.tar.gz -C /opt \
    && mv /opt/sqoop-1.4.7.bin__hadoop-2.6.0 /opt/sqoop \
    && rm /tmp/sqoop.tar.gz

RUN curl -fL --retry 5 --retry-all-errors --connect-timeout 30 \
        https://repo1.maven.org/maven2/com/mysql/mysql-connector-j/8.0.33/mysql-connector-j-8.0.33.jar \
        -o /opt/sqoop/lib/mysql-connector-j-8.0.33.jar

# Use the project's Hadoop settings (copy only the two files, keep the rest of etc/hadoop)
COPY config/core-site.xml config/hdfs-site.xml /opt/hadoop/etc/hadoop/

RUN echo 'export JAVA_HOME=/opt/java/openjdk' >> /opt/hadoop/etc/hadoop/hadoop-env.sh

WORKDIR /opt/hadoop
CMD ["bash"]
