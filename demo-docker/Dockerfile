FROM ubuntu:24.04

# Avoid interactive prompts (tzdata asks for a timezone otherwise)
ENV DEBIAN_FRONTEND=noninteractive

# Install packages once, at build time
RUN apt-get update \
    && apt-get install -y python3 python3-pip vim nano curl \
       apache2 php libapache2-mod-php \
    && rm -rf /var/lib/apt/lists/* \
    && rm -f /var/www/html/index.html

# Copy the web page into Apache's web root
COPY site/ /var/www/html/

WORKDIR /data

# Apache listens on port 80 inside the container
EXPOSE 80

# Run Apache in the foreground: the container lives as long as Apache does
CMD ["apachectl", "-D", "FOREGROUND"]
