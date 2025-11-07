FROM python:3.11-slim

LABEL maintainer="martamatviienko"

WORKDIR /app

COPY . .


RUN pip install --upgrade pip
RUN pip install -r requirements.txt
#EXPOSE 5000
CMD ["python", "script.py", "10", "200"]
