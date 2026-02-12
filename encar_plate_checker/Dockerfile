FROM python:3.13

ENV PYTHONUNBUFFERED=1

WORKDIR /app

RUN pip install poetry poetry-plugin-export

COPY ./poetry.lock ./
COPY ./pyproject.toml ./

RUN poetry export --with-credentials --without-hashes -f requirements.txt --output requirements.txt
RUN pip install --prefer-binary -r requirements.txt

RUN playwright install

COPY ./app ./

CMD ["python3", "app.py"]
