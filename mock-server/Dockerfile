FROM python:3.10-slim
WORKDIR /app

COPY requirements.txt .

RUN sed -i 's/\r$//' requirements.txt
RUN pip install --no-cache-dir -r requirements.txt

COPY . .
RUN sed -i 's/\r$//' app.py

EXPOSE 5000
CMD ["python", "app.py"]