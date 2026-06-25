import anthropic
import os

def generate_readme(project_data: dict, project_name: str) -> str:
    client = anthropic.Anthropic(api_key=os.getenv("ANTHROPIC_API_KEY"))

    structure = "\n".join(project_data["structure"])
    languages = ", ".join(project_data["languages"]) or "desconhecida"
    samples = "\n\n".join(project_data["code_samples"]) or "Nenhuma amostra disponível"

    prompt = f"""Você é um especialista em documentação de software.
Analise o projeto abaixo e gere um README.md profissional em inglês.

Nome do projeto: {project_name}
Linguagens detectadas: {languages}

Estrutura de arquivos:
{structure}

Amostras de código:
{samples}

Gere um README completo com:
- Badges de linguagem
- Descrição clara do projeto
- Funcionalidades principais
- Requisitos
- Instruções de instalação
- Como usar
- Estrutura do projeto
- Licença MIT

Retorne apenas o conteúdo markdown do README, sem explicações adicionais."""

    message = client.messages.create(
        model="claude-sonnet-4-6",
        max_tokens=2048,
        messages=[{"role": "user", "content": prompt}]
    )

    return message.content[0].text