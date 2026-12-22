# Diretrizes Editoriais — Learning Log

Este documento define o padrão seguido tanto pela automação diária quanto pelas revisões manuais antes do merge.

## 1. Seleção do Tema Diário

Priorizar novidades relevantes das **últimas 24–72 horas** dentro dos três eixos principais:
1. **LLMs e Modelos de IA** (lançamentos, atualizações de família de modelos, modelos open-weights, multimodalidade, raciocínio).
2. **Frameworks e Ferramentas de IA / Agentes** (SDKs, protocolos como MCP, orquestração, evals, observabilidade, dev tools).
3. **Benchmarks, Papers e Comparativos Técnicos** (novos benchmarks, análises independentes, papers de alto impacto prático).

### Regras de qualidade na escolha
- **Sem repetição:** verificar `estudos/` antes de escolher o tema para não repetir assuntos cobertos recentemente (a menos que haja uma atualização relevante que justifique uma continuação referenciando o estudo anterior).
- **Fontes primárias primeiro:** priorizar documentação oficial, release notes, repositórios no GitHub, blogs técnicos oficiais e papers (arXiv / laboratórios).
- **Zero invenção de dados:** todos os números de benchmark, preços, janelas de contexto e datas devem ser verificados em fonte pública citada na seção **Referências**. Se um dado não estiver disponível publicamente, declarar explicitamente que ainda não há dados independentes.

## 2. Convenção de Arquivos e Branches

- **Caminho do arquivo:** `estudos/YYYY/MM/YYYY-MM-DD-slug-curto.md` (tudo em minúsculas, sem acentos, palavras separadas por hífen).
- **Branch do PR:** `estudo/YYYY-MM-DD-slug-curto`.
- **Commit:** `docs(estudo): YYYY-MM-DD <título curto>`.
- **Índice:** rodar `python scripts/update_index.py` após criar o estudo para atualizar o `README.md` de forma determinística.

## 3. Padrão de Pull Request

- **Título do PR:** `[Estudo YYYY-MM-DD] <Título do Tema>`
- **Corpo do PR:** incluir resumo rápido, links das fontes consultadas e destaque para a seção **5. Posicionamento Técnico** para revisão rápida do autor antes do merge.
- Ao revisar e aprovar, o autor altera `status: "draft-for-review"` para `status: "published"` (opcional) e faz o merge na `main`.
