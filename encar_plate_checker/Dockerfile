FROM python:3.13

ENV PYTHONUNBUFFERED=1

WORKDIR /app

RUN apt-get update && apt-get install -y \
    wget \
    curl \
    gnupg \
    libnss3 \
    libnspr4 \
    libatk1.0-0 \
    libatk-bridge2.0-0 \
    libcups2 \
    libdrm2 \
    libxkbcommon0 \
    libxcomposite1 \
    libxdamage1 \
    libxfixes3 \
    libxrandr2 \
    libgbm1 \
    libasound2 \
    libpangocairo-1.0-0 \
    libgtk-3-0 \
    fonts-liberation \
    libxshmfence1 \
    libglu1-mesa \
    && rm -rf /var/lib/apt/lists/*

RUN pip install poetry poetry-plugin-export

COPY ./poetry.lock ./
COPY ./pyproject.toml ./

RUN poetry export --with-credentials --without-hashes -f requirements.txt --output requirements.txt
RUN pip install --prefer-binary -r requirements.txt

RUN playwright install chromium

COPY ./app ./

CMD ["python3", "app.py"]
