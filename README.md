## Técnicas Aplicadas

As técnicas abaixo foram aplicadas no prompt otimizado em [`prompts/bug_to_user_story_v2.yml`](prompts/bug_to_user_story_v2.yml) (versão `v2.2`).

- **Role Prompting**
  - O `system_prompt` define claramente o papel do modelo (Product Manager sênior focado em qualidade), garantindo consistência de tom e foco em valor de negócio na frase “para que…”.

- **Few-shot Learning**
  - O prompt inclui exemplos completos de **entrada → saída** cobrindo os padrões presentes no dataset `datasets/bug_to_user_story.jsonl` (UI/UX, validação, layout mobile, contagem/regra de negócio, cross-browser, cálculo numérico, integração, segurança/papéis).
  - Objetivo: aumentar similaridade com o “ground truth” (melhorando **F1/Correctness**) ao ensinar exatamente o formato e as frases esperadas.

- **Chain of Thought (CoT)**
  - O prompt instrui um **processo mental/checklist** (“Regras de Ouro”) para: escolher persona específica, não inventar informações, e preservar números/logs/endpoints do bug.
  - Objetivo: reduzir omissões (melhorando **F1**) e reduzir alucinações (melhorando **Precision**).

- **Skeleton of Thought**
  - O prompt impõe uma **estrutura fixa** por tipo (SIMPLE/MEDIUM/COMPLEX) e seções condicionais (ex: `## Exemplo de Cálculo` apenas quando houver números).
  - Objetivo: padronizar a saída e aumentar previsibilidade, contribuindo para **Clarity** e estabilidade das métricas.

- **Rubric-based Prompting**
  - As “Regras de Ouro” funcionam como uma mini-rúbrica: persona específica, não inventar, preservar dados concretos, e seguir formato.
  - Objetivo: alinhar a resposta ao que a avaliação penaliza (overgeneration e divergência do esperado).

## O que foi alterado do prompt original (v1 → v2) e por quê

O prompt original [`prompts/bug_to_user_story_v1.yml`](prompts/bug_to_user_story_v1.yml) era intencionalmente simples (apenas “analise e crie uma user story”), o que gera saídas inconsistentes e difíceis de avaliar.

No prompt otimizado (`v2`), as principais mudanças foram:

- **Definição explícita de comportamento e restrições**
  - **Antes (v1)**: sem regras sobre não inventar dados, sem padrões de seções.
  - **Depois (v2)**: regras explícitas para **não alucinar** e para **preservar dados** do relato (números, logs, endpoints), que são essenciais para **Precision** e **F1**.

- **Padronização do formato de saída**
  - **Antes (v1)**: formato livre.
  - **Depois (v2)**: formato consistente com exemplos e estrutura esperada (User Story + “Critérios de Aceitação” em lista plana com `- Dado / - Quando / - Então / - E`).
  - Motivo: aumentar similaridade estrutural com referências e reduzir variação (melhora **Clarity**, **F1** e **Correctness**).

- **Tratamento de edge cases guiado pelo dataset**
  - **Cálculo/valores**: inclusão opcional de `## Exemplo de Cálculo` para reproduzir números e fórmulas presentes no bug.
  - **Compatibilidade**: regra de paridade para casos cross-browser/cross-platform (ex: Safari vs Chrome).
  - **Regra de negócio implícita**: reforço de critérios como “incluir apenas status ativo” quando o bug indicar esse filtro.
  - **Integração/erros**: exigência de `## Contexto Técnico` quando houver endpoints/logs/status codes.
  - Motivo: evitar omissões recorrentes (aumenta **F1/Correctness**) e evitar extrapolações (aumenta **Precision**).

- **Ampliação de exemplos (Few-shot)**
  - **Antes (v1)**: nenhum exemplo.
  - **Depois (v2)**: exemplos completos cobrindo os principais padrões do dataset.
  - Motivo: reduzir ambiguidade sobre o que “parece” uma boa user story para este desafio e melhorar aderência ao ground truth (melhora **F1** e **Correctness**).

## Como essas mudanças miram as métricas do desafio

- **F1-Score / Correctness**
  - Ensinar o formato e frases esperadas via few-shot e exigir que dados específicos do bug apareçam na saída (números, thresholds, endpoints, mensagens).

- **Precision**
  - Regras anti-alucinação (“usar apenas informações do bug”) + seções condicionais (não gerar `Contexto Técnico`/`Exemplo de Cálculo` sem evidência).

- **Clarity / Helpfulness**
  - Estrutura fixa e previsível, com separação de seções; user story sempre com persona + ação + benefício.
