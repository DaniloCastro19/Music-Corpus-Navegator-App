FROM python:3.12-slim
WORKDIR /app
COPY pyproject.toml .
COPY . .
RUN pip install --upgrade pip setuptools 
RUN pip install --no-cache-dir -e ".[ui]"
CMD ["python", "app/main.py"]

RUN rm -rf /root/.cache/pip
