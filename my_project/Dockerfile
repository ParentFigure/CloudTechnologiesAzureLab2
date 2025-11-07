FROM python:3.11-slim

LABEL maintainer="martamatviienko"

RUN apt-get update 
RUN apt-get install -y pkg-config

RUN apt-get install -y default-libmysqlclient-dev
RUN apt-get install -y build-essential

WORKDIR /app

COPY . .

RUN pip install --upgrade pip
RUN pip install -r requirements.txt

EXPOSE 5000

CMD ["flask", "run", "--host=0.0.0.0"]