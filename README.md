# Rag_app

This is an implementation of the RAG model for question answering

## Requirement

-Python 3.8 or later

### Install Python using Miniconda

1) Download and install miniconda 

2) create a new environment using following command:
```bash
$ conda create -n rag-app python=3.8
```
3) Activate the environment using following command:
```bash
$ conda activate rag-app
```

### (optional) Setup you command line interface for better readability
```bash
export PS1="\[\033[01;32m\]\u@\h:\w\n\[\033[00m\]\$"
```

## Installation

### Install the required packages
```bash
$ pip install -r requirements.txt 
```

### Setup the environment variables

```bash
$ cp .env.example .env
```

set your environment variables in `.env` file. Like `OPENAI_API_KEY` value.

## Run Docker Compose Services
```bash 
$ cd docker 
$ cp .env.example .env
```

- update `.env` with your credentials

```
$ cd docker 
$ sudo docker compose up -d 
```


## Run FastAPI server 

```bash
$ uvicorn main:app --reload --host 0.0.0.0 --port 5000 
```
## POSTMAN Collection
Download the POSTMAN collection from [/assets/mini-rag-app.postman_collection.json](/assets/mini-rag-app.postman_collection.json)