# Learning Log

Diário técnico de estudos, análises de lançamentos, benchmarks e posicionamento crítico sobre **LLMs, Frameworks/Ferramentas de IA & Agentes e Papers**.

O objetivo deste repositório é manter uma cadência diária de estudo aplicado e *build in public*, transformando novidades técnicas em análises estruturadas, comparáveis e com visão prática de engenharia.

---

## Temas Prioritários

- **LLMs & Modelos de IA:** lançamentos de novos modelos, arquitetura, janelas de contexto, custos, capacidades multimodais e raciocínio.
- **Frameworks & Agentes:** SDKs, orquestração de agentes, MCP, tool calling, avaliação (evals) e ferramentas para desenvolvedores.
- **Benchmarks & Papers:** avaliações comparativas, metodologias de teste, limitações reais e tradução de pesquisa para produção.

---

## Índice de Estudos

<!-- STUDIES_INDEX_START -->
Total de estudos publicados: **3**

| Data | Categoria | Estudo |
| :--- | :--- | :--- |
| `2026-12-24` | LLM | [Moonshot Kimi K3.2 Flash: 1M de contexto a US$ 0,30/1M e o paradoxo da verbosidade](estudos/2026/12/2026-12-24-kimi-k3-2-flash.md) |
| `2026-12-23` | LLM | [Claude Opus 5.6 e Sonnet 5.6: thinking obrigatório, 1M de contexto e Claude 3D Builds](estudos/2026/12/2026-12-23-claude-opus-sonnet-5-6.md) |
| `2026-12-22` | LLM | [Google Gemini Helium: eficiência de tokens, contexto longo e subagentes paralelos](estudos/2026/12/2026-12-22-gemini-helium.md) |
<!-- STUDIES_INDEX_END -->

---

## Metodologia de Cada Estudo

Cada publicação segue o template em [templates/estudo-diario.md](templates/estudo-diario.md) com foco em cinco pilares:

1. **Contexto e Lançamento:** o que foi anunciado, por quem e por que importa agora.
2. **O que diz a documentação oficial:** fatos verificáveis, arquitetura, especificações, APIs e limites documentados.
3. **Testes, capacidades e limitações:** resultados de benchmarks, testes práticos e pontos onde a solução ainda falha.
4. **Comparativo de mercado:** como se posiciona frente a modelos ou frameworks concorrentes.
5. **Posicionamento técnico:** análise crítica revisada antes do merge sobre adoção prática, trade-offs e impacto real.

---

## Fluxo Diário

1. Todos os dias às **09:00 (horário de Brasília)**, a automação do Antigravity pesquisa novidades relevantes das últimas 24h nos temas prioritários.
2. Gera o estudo em `estudos/YYYY/MM/YYYY-MM-DD-slug.md` e atualiza este índice via `scripts/update_index.py`.
3. Abre um **Pull Request** com o rascunho completo e as fontes citadas.
4. O autor revisa a seção **Posicionamento Técnico**, ajusta sua opinião pessoal e realiza o **merge na `main`**.

Consulte [GUIDELINES.md](GUIDELINES.md) para as regras editoriais completas.
