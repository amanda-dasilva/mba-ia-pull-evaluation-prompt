"""
Testes automatizados para validação de prompts.
"""
import pytest
import yaml
import sys
from pathlib import Path

# Adicionar src ao path
sys.path.insert(0, str(Path(__file__).parent.parent / "src"))

from utils import validate_prompt_structure

def load_prompts(file_path: str):
    """Carrega prompts do arquivo YAML."""
    with open(file_path, 'r', encoding='utf-8') as f:
        return yaml.safe_load(f)


@pytest.fixture(scope='module')
def prompt_data():
    prompt_file = Path(__file__).parent.parent / 'prompts' / 'bug_to_user_story_v2.yml'
    prompts = load_prompts(str(prompt_file))
    prompt_key = next(iter(prompts))
    return prompts[prompt_key]


class TestPrompts:
    def test_prompt_has_system_prompt(self, prompt_data):
        """Verifica se o campo 'system_prompt' existe e não está vazio."""
        assert 'system_prompt' in prompt_data, 'system_prompt ausente no YAML'
        assert isinstance(prompt_data['system_prompt'], str)
        assert prompt_data['system_prompt'].strip(), 'system_prompt está vazio'

    def test_prompt_has_role_definition(self, prompt_data):
        """Verifica se o prompt define uma persona (ex: "Você é um Product Manager")."""
        text = prompt_data['system_prompt'].lower()
        assert 'você é' in text or 'product manager' in text or 'persona' in text, \
            'Não foi encontrada definição de papel ou persona no system_prompt'

    def test_prompt_mentions_format(self, prompt_data):
        """Verifica se o prompt exige formato Markdown ou User Story padrão."""
        text = (prompt_data.get('system_prompt', '') + ' ' + prompt_data.get('user_prompt', '')).lower()
        assert 'markdown' in text or 'user story' in text or 'como ' in text, \
            'O prompt deve mencionar Markdown ou formato de User Story'

    def test_prompt_has_few_shot_examples(self, prompt_data):
        """Verifica se o prompt contém exemplos de entrada/saída (técnica Few-shot)."""
        examples = prompt_data.get('few_shot_examples')
        assert isinstance(examples, list) and len(examples) >= 2, \
            'few_shot_examples deve conter pelo menos 2 exemplos'
        for example in examples:
            assert 'input' in example and 'output' in example, \
                'Cada exemplo deve ter input e output'

    def test_prompt_no_todos(self, prompt_data):
        """Garante que você não esqueceu nenhum `[TODO]` no texto."""
        raw_text = yaml.dump(prompt_data).lower()
        assert '[todo]' not in raw_text and 'todo' not in raw_text, \
            'O prompt não deve conter TODOs'

    def test_minimum_techniques(self, prompt_data):
        """Verifica (através dos metadados do yaml) se pelo menos 2 técnicas foram listadas."""
        techniques = prompt_data.get('techniques_applied', [])
        assert isinstance(techniques, list) and len(techniques) >= 2, \
            'Devem estar listadas pelo menos 2 técnicas em techniques_applied'


if __name__ == "__main__":
    pytest.main([__file__, "-v", "--tb=short"])
