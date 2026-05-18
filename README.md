# Pull, Otimização e Avaliação de Prompts com LangChain e LangSmith

## Objetivo

Você deve entregar um software capaz de:

1. **Fazer pull de prompts** do LangSmith Prompt Hub contendo prompts de baixa qualidade
2. **Refatorar e otimizar** esses prompts usando técnicas avançadas de Prompt Engineering
3. **Fazer push dos prompts otimizados** de volta ao LangSmith
4. **Avaliar a qualidade** através de métricas customizadas (Helpfulness, Correctness, F1-Score, Clarity, Precision)
5. **Atingir pontuação mínima** de 0.9 (90%) em todas as métricas de avaliação

---

## Exemplo no CLI

**Exemplo de prompt RUIM (v1) — apenas ilustrativo, para você entender o ponto de partida:**

```
==================================================
Prompt: {seu_username}/bug_to_user_story_v1
==================================================

Métricas Derivadas:
  - Helpfulness: 0.45 ✗
  - Correctness: 0.52 ✗

Métricas Base:
  - F1-Score: 0.48 ✗
  - Clarity: 0.50 ✗
  - Precision: 0.46 ✗

❌ STATUS: REPROVADO
⚠️  Métricas abaixo de 0.9: helpfulness, correctness, f1_score, clarity, precision
```

**Exemplo de prompt OTIMIZADO (v2) — seu objetivo é chegar aqui:**

```bash
# Após refatorar os prompts e fazer push
python src/push_prompts.py

# Executar avaliação
python src/evaluate.py

Executando avaliação dos prompts...
==================================================
Prompt: {seu_username}/bug_to_user_story_v2
==================================================

Métricas Derivadas:
  - Helpfulness: 0.94 ✓
  - Correctness: 0.96 ✓

Métricas Base:
  - F1-Score: 0.93 ✓
  - Clarity: 0.95 ✓
  - Precision: 0.92 ✓

✅ STATUS: APROVADO - Todas as métricas >= 0.9
```
---

## Tecnologias obrigatórias

- **Linguagem:** Python 3.9+
- **Framework:** LangChain
- **Plataforma de avaliação:** LangSmith
- **Gestão de prompts:** LangSmith Prompt Hub
- **Formato de prompts:** YAML

---

## Pacotes recomendados

```python
from langchain import hub  # Pull e Push de prompts
from langsmith import Client  # Interação com LangSmith API
from langsmith.evaluation import evaluate  # Avaliação de prompts
from langchain_openai import ChatOpenAI  # LLM OpenAI
from langchain_google_genai import ChatGoogleGenerativeAI  # LLM Gemini
```

---

## OpenAI

- Crie uma **API Key** da OpenAI: https://platform.openai.com/api-keys
- **Modelo de LLM para responder**: `gpt-4o-mini`
- **Modelo de LLM para avaliação**: `gpt-4o`
- **Custo estimado:** ~$1-5 para completar o desafio

## Gemini (modelo free)

- Crie uma **API Key** da Google: https://aistudio.google.com/app/apikey
- **Modelo de LLM para responder**: `gemini-2.5-flash`
- **Modelo de LLM para avaliação**: `gemini-2.5-flash`
- **Limite:** 15 req/min, 1500 req/dia

---

## Requisitos

### 1. Pull do Prompt inicial do LangSmith

O repositório base já contém prompts de **baixa qualidade** publicados no LangSmith Prompt Hub. Sua primeira tarefa é criar o código capaz de fazer o pull desses prompts para o seu ambiente local.

**Tarefas:**

1. Configurar suas credenciais do LangSmith no arquivo `.env` (conforme o arquivo `.env.example`)
2. Implementar o script `src/pull_prompts.py` (esqueleto já existe) que:
   - Conecta ao LangSmith usando suas credenciais
   - Faz pull do seguinte prompt:
     - `leonanluppi/bug_to_user_story_v1`
   - Salva o prompt localmente em `prompts/bug_to_user_story_v1.yml`

---

### 2. Otimização do Prompt

Agora que você tem o prompt inicial, é hora de refatorá-lo usando as técnicas de prompt aprendidas no curso.

**Tarefas:**

1. Analisar o prompt em `prompts/bug_to_user_story_v1.yml`
2. Criar um novo arquivo `prompts/bug_to_user_story_v2.yml` com suas versões otimizadas
3. Aplicar **obrigatoriamente Few-shot Learning** (exemplos claros de entrada/saída) e **pelo menos uma** das seguintes técnicas adicionais:
   - **Chain of Thought (CoT)**: Instruir o modelo a "pensar passo a passo"
   - **Tree of Thought**: Explorar múltiplos caminhos de raciocínio
   - **Skeleton of Thought**: Estruturar a resposta em etapas claras
   - **ReAct**: Raciocínio + Ação para tarefas complexas
   - **Role Prompting**: Definir persona e contexto detalhado
4. Documentar no `README.md` quais técnicas você escolheu e por quê

**Requisitos do prompt otimizado:**

- Deve conter **instruções claras e específicas**
- Deve incluir **regras explícitas** de comportamento
- Deve ter **exemplos de entrada/saída** (Few-shot) — **obrigatório**
- Deve incluir **tratamento de edge cases**
- Deve usar **System vs User Prompt** adequadamente

---

### 3. Push e Avaliação

Após refatorar os prompts, você deve enviá-los de volta ao LangSmith Prompt Hub.

**Tarefas:**

1. Implementar o script `src/push_prompts.py` (esqueleto já existe) que:
   - Lê os prompts otimizados de `prompts/bug_to_user_story_v2.yml`
   - Faz push para o LangSmith com nomes versionados:
     - `{seu_username}/bug_to_user_story_v2`
   - Adiciona metadados (tags, descrição, técnicas utilizadas)
2. Executar o script e verificar no dashboard do LangSmith se os prompts foram publicados
3. Deixá-lo público

---

## Técnica Aplicadas (Fase 2)

1. **Role Prompting**
   - Definição: instruir o modelo a atuar como um Product Manager experiente.
   - Justificativa: melhora a qualidade da user story, tornando a saída mais orientada a produto.
   - Aplicação: o system prompt define persona, papel e responsabilidade do assistente.

2. **Few-shot Learning**
   - Definição: fornecer exemplos claros de entrada e saída.
   - Justificativa: reduz ambiguidade de formato e ajuda o modelo a reproduzir a estrutura desejada.
   - Aplicação: `few_shot_examples` contém dois exemplos de bug e a user story esperada.

3. **Chain of Thought**
   - Definição: encorajar raciocínio passo a passo antes da resposta final.
   - Justificativa: melhora análise de impacto, causas e critérios de aceitação.
   - Aplicação: o system prompt orienta explicitamente a pensar em problema, impacto e solução.

---

## Resultados Finais

- Prompt otimizado criado: `prompts/bug_to_user_story_v2.yml`
- Scripts implementados:
  - `src/pull_prompts.py`
  - `src/push_prompts.py`
  - `tests/test_prompts.py`
- Avaliação final no LangSmith: deve ser executada localmente com credenciais válidas.

| Prompt | Helpfulness | Correctness | F1-Score | Clarity | Precision |
| --- | --- | --- | --- | --- | --- |
| v1 | 0.45 | 0.52 | 0.48 | 0.50 | 0.46 |
| v2 | _A validar após execução_ | _A validar após execução_ | _A validar após execução_ | _A validar após execução_ | _A validar após execução_ |

> Observação: os valores reais de v2 devem ser registrados após executar o fluxo de push e avaliação com LangSmith.

---

## Como Executar

### Pré-requisitos

1. Crie e ative um ambiente virtual Python.
2. Instale as dependências:

```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

3. Configure o arquivo `.env` com:

- `LANGSMITH_API_KEY`
- `LANGSMITH_ENDPOINT`
- `USERNAME_LANGSMITH_HUB`
- `OPENAI_API_KEY` ou `GOOGLE_API_KEY`
- `LLM_PROVIDER` e `LLM_MODEL`

### Passo a passo

1. Puxar o prompt inicial:

```bash
python src/pull_prompts.py
```

2. Atualizar o prompt otimizado em `prompts/bug_to_user_story_v2.yml`.

3. Enviar o prompt otimizado ao LangSmith:

```bash
python src/push_prompts.py
```

4. Executar a avaliação:

```bash
python src/evaluate.py
```

5. Rodar os testes de validação do prompt:

```bash
pytest tests/test_prompts.py
```

---

## Estrutura do projeto

- `.env.example` — template de variáveis de ambiente
- `requirements.txt` — dependências Python
- `prompts/bug_to_user_story_v1.yml` — prompt inicial
- `prompts/bug_to_user_story_v2.yml` — prompt otimizado criado
- `datasets/bug_to_user_story.jsonl` — dataset de avaliação
- `src/pull_prompts.py` — script de pull do LangSmith
- `src/push_prompts.py` — script de push para LangSmith
- `src/evaluate.py` — avaliação automática pronta
- `src/metrics.py` — métricas customizadas
- `src/utils.py` — funções auxiliares
- `tests/test_prompts.py` — testes de validação do prompt
