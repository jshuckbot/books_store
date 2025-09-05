FROM python:3.13.7-slim-bookworm

ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1
ENV PIP_DISABLE_PIP_VERSION_CHECK 1

WORKDIR /code

COPY . /code

RUN pip install --upgrade pip && pip install poetry==1.8 && cd /code && poetry install --no-root

