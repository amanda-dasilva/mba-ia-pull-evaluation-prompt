"""
Script para fazer pull de prompts do LangSmith Prompt Hub.

Este script:
1. Conecta ao LangSmith usando credenciais do .env
2. Faz pull dos prompts do Hub
3. Salva localmente em prompts/bug_to_user_story_v1.yml
"""

import os
import sys
from pathlib import Path
from dotenv import load_dotenv
from langchain import hub
from utils import save_yaml, check_env_vars, print_section_header

load_dotenv()

PROMPT_NAME = "leonanluppi/bug_to_user_story_v1"
OUTPUT_FILE = Path("prompts/bug_to_user_story_v1.yml")


def extract_prompt_texts(prompt) -> tuple[str, str]:
    """Extrai os textos de system e user de um ChatPromptTemplate."""
    system_texts = []
    user_texts = []

    if hasattr(prompt, 'messages'):
        for message in prompt.messages:
            role = getattr(message, 'role', '').lower()
            template = getattr(getattr(message, 'prompt', None), 'template', None)
            if not template:
                continue
            if role == 'system':
                system_texts.append(template)
            elif role == 'user':
                user_texts.append(template)

    return "\n\n".join(system_texts).strip(), "\n\n".join(user_texts).strip()


def pull_prompts_from_langsmith() -> bool:
    """Faz pull do prompt do LangSmith e salva localmente."""
    if not check_env_vars(['LANGSMITH_API_KEY']):
        return False

    print_section_header("Pull do prompt inicial")

    try:
        prompt = hub.pull(
            PROMPT_NAME,
            api_key=os.getenv('LANGSMITH_API_KEY'),
            api_url=os.getenv('LANGSMITH_ENDPOINT')
        )
    except Exception as e:
        print(f"❌ Falha ao puxar o prompt '{PROMPT_NAME}': {e}")
        return False

    if isinstance(prompt, dict) and 'system_prompt' in prompt and 'user_prompt' in prompt:
        prompt_data = prompt
    else:
        system_prompt, user_prompt = extract_prompt_texts(prompt)
        if not system_prompt or not user_prompt:
            print("❌ Não foi possível extrair system_prompt e user_prompt do prompt puxado.")
            return False

        prompt_data = {
            'description': 'Prompt inicial puxado do LangSmith Prompt Hub.',
            'system_prompt': system_prompt,
            'user_prompt': user_prompt,
            'version': 'v1',
            'created_at': '2025-01-15',
            'tags': ['bug-analysis', 'user-story', 'product-management']
        }

    output = {OUTPUT_FILE.stem: prompt_data}
    saved = save_yaml(output, OUTPUT_FILE)

    if saved:
        print(f"✓ Prompt salvo em: {OUTPUT_FILE}")
        return True

    return False


def main() -> int:
    if pull_prompts_from_langsmith():
        return 0
    return 1


if __name__ == "__main__":
    sys.exit(main())
