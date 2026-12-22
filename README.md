# Mini RAG

```
A modular RAG backend built with Python, FastAPI and MongoDB, featuring custom LLM provider abstractions, direct OpenAI and Cohere SDK integrations, and selective use of LangChain for document ingestion and text splitting.
```

## Requirement


#### Install python using MiniConda

```bash
$ conda create -n mini-rag-app python=3.14
$ conda activate mini-rag-app

```



## Installation

### Install the required packages

```bash
$ pip install -r requirements.txt 
```

```zsh
python -m pip install -r src/requirements.txt
```

### Setup the environment variables

```bash
$ cp .env.example .env
```
Set your environment variables in the `.env` file. Like `OPENAI_API_KEY` value .

## Run the FastAPI server 

```bash
$ uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

## Run Docker Compose Services 

```bash
$ cd docker
$ cp .env.example .env
```

- update `.env` with your cerdentials


```bash