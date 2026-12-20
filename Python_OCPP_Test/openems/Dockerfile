FROM eclipse-temurin:21-jre

ARG OPENEMS_VERSION=2026.11.0
WORKDIR /opt/openems

RUN apt-get update \
    && apt-get install -y --no-install-recommends curl \
    && rm -rf /var/lib/apt/lists/* \
    && curl -fsSL "https://github.com/OpenEMS/openems/releases/download/${OPENEMS_VERSION}/openems-edge.jar" \
       -o /opt/openems/openems-edge.jar \
    && mkdir -p /var/lib/openems/config /var/lib/openems/data

EXPOSE 8075 8080

CMD ["java", "-Dfelix.cm.dir=/var/lib/openems/config", "-Dopenems.data.dir=/var/lib/openems/data", "-jar", "/opt/openems/openems-edge.jar"]
