FROM python:3.13-slim
WORKDIR /srv
COPY . .
RUN pip install --no-cache-dir -r requirements.txt
CMD ["flask", "run", "--host", "0.0.0.0", "--port", "8000"]
