> [!note]
> **For prof. Hamza Salem:**
> 
> *This project was initially developed as a part of a hackathon [AIWW](https://ai.itmo.ru/workshopweek). This project implements a RAG pipeline with additional filtering steps to partially take the load of the common chat-based support system that exists in common enterprises.*
> 
> *I was the team leader in this project and was defending it at the final presentation, so you can ask me any question about the project.*
>
> *I have translated the READMEs of this project, but the presentation is in Russian, however, we can discuss it during the call.*


# Automation of the First Line of Technical Support
## Case Information
- Case Provider: X5 Group
- Case Owner: Alexander Potehin

## Developers
- [Alexey Bezgin](https://github.com/elderberry17)
- [Alexey Tkachenko](https://github.com/da-the-dev/)
- [Vera Krasnobaeva](https://github.com/Vera-bahval)
- [Grigory Matsnev](https://github.com/pe51k)
- [Yakov Marchenkov](https://github.com/RipYashok)

## Description 
### Problem
Companies use rudimentary scripted bots to automate the first line of technical support. This approach leads to poor quality of user request handling: according to our calculations, at X5 **it takes an average of 4 messages to resolve 1 question**.

### Consequences
- **Reduced employee productivity:** Employees struggle with support instead of solving work tasks.
- **Suboptimal operator load:** The long, complex path forces users to contact operators directly.

### Goal
Improve employee productivity and optimize operator workload.

### Hypothesis
***Is it possible to reduce the number of messages required to resolve a question from four to one with high accuracy?***

## Demo
![alt text](docs/Screenshot_20250316_145851.png)
![alt text](docs/slide1.png)
[Pitch Deck](https://docs.google.com/presentation/d/13u_uFyIiNPq9zfIsR0k9h7TdQb-Igl1ggD3D6oNo4Rc/edit?usp=sharing)


## Launch
### Docker 
```
docker compose up -d
```

## How to Start
### Prerequisites
- [`uv`](https://docs.astral.sh/uv/getting-started/installation/)
- [`ollama`](https://ollama.com/download)
- Download all models with `ollama` servin*g (`ollama serve`)*:
```bash
$ ollama pull qwen3:8b
$ ollama pull bge-m3:latest
```
- Start containers:
```bash
$ docker compose up -d
```
- Add the embedded data:
```
$ cd base_up
$ uv run python -m fill_in_DB
```
- Go to `localhost:3000` (LangFuse), create an account, login, create an organization, create a project, and get the private and public keys
- Copy `.env.example` into `.env`
- Fill in the keys from LangFuse
- Run the app
```
$ uv run python -m src.ui
```
  Before running the app, make sure that the containers are up and the ollama is serving (`ollama serve`)

### File and Directory Descriptions
```
├── src/            # Source code
├── base_up/        # Scripts for seeding the Qdrant knowledge base
├── scripts/        # Utility scripts
├── docs/           # Images for README.md
└── .env.example    # Starter .env  