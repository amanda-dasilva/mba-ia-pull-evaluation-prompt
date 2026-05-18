"""
Script para fazer push de prompts otimizados ao LangSmith Prompt Hub.

Este script:
1. Lê os prompts otimizados de prompts/bug_to_user_story_v2.yml
2. Valida os prompts
3. Faz push PÚBLICO para o LangSmith Hub
4. Adiciona metadados (tags, descrição, técnicas utilizadas)

SIMPLIFICADO: Código mais limpo e direto ao ponto.
"""

import os
import sys
from pathlib import Path
from dotenv import load_dotenv
from langchain import hub
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.prompts.chat import SystemMessagePromptTemplate, HumanMessagePromptTemplate
from utils import load_yaml, check_env_vars, print_section_header

load_dotenv()

PROMPT_PATH = Path("prompts/bug_to_user_story_v2.yml")


def build_prompt_template(prompt_data: dict) -> ChatPromptTemplate:
    system_prompt = prompt_data.get('system_prompt', '').strip()
    user_prompt = prompt_data.get('user_prompt', '').strip()

    if not system_prompt or not user_prompt:
        raise ValueError('system_prompt e user_prompt são obrigatórios para criar o prompt.')

    system_message = SystemMessagePromptTemplate.from_template(system_prompt)
    user_message = HumanMessagePromptTemplate.from_template(user_prompt)

    return ChatPromptTemplate.from_messages([system_message, user_message])


def push_prompt_to_langsmith(prompt_name: str, prompt_data: dict) -> bool:
    """
    Faz push do prompt otimizado para o LangSmith Hub (PÚBLICO).

    Args:
        prompt_name: Nome do prompt
        prompt_data: Dados do prompt

    Returns:
        True se sucesso, False caso contrário
    """
    api_key = os.getenv('LANGSMITH_API_KEY')
    api_url = os.getenv('LANGSMITH_ENDPOINT')

    if not api_key:
        print('❌ LANGSMITH_API_KEY não configurada.')
        return False

    prompt_template = build_prompt_template(prompt_data)
    description = prompt_data.get('description', 'Prompt otimizado para gerar user stories a partir de relatos de bug.')
    tags = prompt_data.get('tags', [])
    techniques = prompt_data.get('techniques_applied', [])
    readme = f"{description}\n\nTécnicas aplicadas: {', '.join(techniques)}"

    try:
        print(f"   Enviando prompt para o LangSmith Hub: {prompt_name}")
        repo_url = hub.push(
            prompt_name,
            prompt_template,
            api_key=api_key,
            api_url=api_url,
            new_repo_is_public=True,
            new_repo_description=description,
            readme=readme,
            tags=tags
        )

        print(f"✓ Prompt enviado com sucesso: {repo_url}")
        return True

    except Exception as e:
        print(f"❌ Erro ao enviar prompt: {e}")
        return False


def validate_prompt(prompt_data: dict) -> tuple[bool, list]:
    """
    Valida estrutura básica de um prompt (versão simplificada).

    Args:
        prompt_data: Dados do prompt

    Returns:
        (is_valid, errors) - Tupla com status e lista de erros
    """
    errors = []
    required_fields = [
        'description',
        'system_prompt',
        'user_prompt',
        'version',
        'tags',
        'techniques_applied'
    ]

    for field in required_fields:
        if not prompt_data.get(field):
            errors.append(f"Campo obrigatório faltando: {field}")

    if not isinstance(prompt_data.get('few_shot_examples', []), list) or len(prompt_data.get('few_shot_examples', [])) < 2:
        errors.append('Devem existir pelo menos 2 exemplos de Few-shot em few_shot_examples.')

    if len(prompt_data.get('techniques_applied', [])) < 2:
        errors.append('Pelo menos 2 técnicas devem estar listadas em techniques_applied.')

    return (len(errors) == 0, errors)


def main() -> int:
    print_section_header('Push de prompt otimizado')

    if not check_env_vars(['LANGSMITH_API_KEY', 'USERNAME_LANGSMITH_HUB']):
        return 1

    prompt_yaml = load_yaml(PROMPT_PATH)
    if not prompt_yaml:
        return 1

    prompt_key = next(iter(prompt_yaml))
    prompt_data = prompt_yaml[prompt_key]
    valid, errors = validate_prompt(prompt_data)

    if not valid:
        print('❌ Validação do prompt falhou:')
        for error in errors:
            print(f'  - {error}')
        return 1

    prompt_name = f"{os.getenv('USERNAME_LANGSMITH_HUB')}/bug_to_user_story_v2"
    if not push_prompt_to_langsmith(prompt_name, prompt_data):
        return 1

    print('✓ Push concluído. Verifique o prompt no LangSmith Hub e publique-o como público.')
    return 0


if __name__ == "__main__":
    sys.exit(main())
