---
name: ava-sync-conteudo
description: Consulta o material das disciplinas do semestre 2026/2 (slides, apostilas, listas, roteiros de laboratório e enunciados de atividades) baixado do AVA pelo AVA Sync. Use quando o usuário perguntar sobre conteúdo de aula, pedir resumo, explicação, revisão para prova, ajuda com lista de exercícios ou com um trabalho de Administração da Produção e Logística, Álgebra Linear, Desenvolvimento Web, Marketing, Projeto de Sistemas ou Redes de Computadores.
---

# Conteúdo das disciplinas (AVA Sync)

Repositório: https://github.com/luizhbsantos17/ava-sync-conteudo
Conteúdo sincronizado do AVA da faculdade (curso de Sistemas de Informação, 2026/2). Tudo está em português.

## Como encontrar um arquivo

1. Leia primeiro o [`INDICE.md`](../../../INDICE.md), que lista todos os arquivos por disciplina e pasta, cada um com link relativo e link *raw*.
2. Para ler o conteúdo, abra o link **raw**, que tem o formato:
   `https://raw.githubusercontent.com/luizhbsantos17/ava-sync-conteudo/main/<caminho com URL-encode>`
3. Não tente adivinhar caminhos: os nomes têm acentos, espaços e, em `_arquivos/`, um prefixo de hash (ex.: `bc674a36_1.Redes_aula01.pdf`). Copie o link do índice.

## Estrutura de cada disciplina

```
<Disciplina> - <Professor>/
├── Materiais/      material de aula organizado pelos tópicos do AVA
├── Atividades/     enunciados de tarefas e anexos (<nome da atividade>_anexos/)
├── _arquivos/      arquivos linkados dentro de páginas do AVA (prefixo de hash)
└── _imagens/       imagens das páginas (normalmente dá para ignorar)
```

Arquivos com o mesmo nome e prefixos de hash diferentes em `_arquivos/` costumam ser cópias ou versões da mesma aula. Prefira a versão de `Materiais/` quando ela existir.

## Mapa das disciplinas

| Disciplina | Professor | Onde está o principal |
|---|---|---|
| Administração da Produção e Logística | Adelson Pereira do Nascimento | `Materiais/Parte 1` (histórico da logística, mapeamento de processos) e `Parte 2` (logística de produção, indicadores) |
| Álgebra Linear | Graziela Barboza Guaitolini | `Materiais/` por tópico: Matrizes, Espaço Vetorial, Transformação Linear, Autovalores e Autovetores, além do plano de ensino |
| Desenvolvimento Web | Elinario Santos Costa | `Materiais/Geral`: UX/UI, Scrum, Bootstrap 5, MVP, barema de avaliação. `Atividades/`: Bootstrap 5 |
| Marketing | Ronaldo Marques | `Materiais/UNID I` e `UNID II` (listas de exercícios), além do trabalho final de marketing digital |
| Projeto de Sistemas | Fabiano B. Ruy | `Materiais/Materiais/PS.A01…A18` (slides por aula, do cap. 2 ao 6) e `ProjetoSistemas.Apostila.2018.pdf`. `Atividades/`: entregas E01 a E04 (projeto IPizza) |
| Redes de Computadores | Gilmar Luiz Vassoler | `Materiais/Paginas/Aula NN (...).html`: páginas das aulas 01 a 27, provas A1/A2, trabalho A4 e laboratórios. Slides e notas em `_arquivos/` |

## Formatos

- **PDF / PPTX / DOCX / XLSX:** material do professor. Pelo link raw, o arquivo é baixado como binário. Se você não conseguir ler o formato, diga isso ao usuário em vez de inventar o conteúdo.
- **HTML** (Redes): páginas e notas de aula exportadas do AVA. São legíveis como texto e a maior parte do conteúdo de Redes está nelas.
- **.py / .pcapng** (Redes): scripts e capturas usados nos laboratórios.

## Regras ao responder

- Cite o arquivo de origem (nome e link) em toda afirmação tirada do material.
- Separe o que está no material do que é conhecimento geral seu.
- Datas de entrega aparecem no nome das atividades (ex.: `E04 ... até 12-11`). Confira no nome do arquivo antes de afirmar um prazo.
- Dois livros-texto comerciais de Álgebra Linear (Boldrini; Anton & Rorres) existem só na cópia local do aluno e **não** estão no repositório.
