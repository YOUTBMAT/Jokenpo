# 🪨📄✂️ Jokenpô Ultimate — 21 Opções

<p align="center">
  <img src="https://img.shields.io/badge/Language-Python-3776AB?style=for-the-badge&logo=python&logoColor=white" alt="Linguagem Principal">
  <img src="https://img.shields.io/github/repo-size/YOUTBMAT/Jokenpo?color=blue&style=for-the-badge" alt="Tamanho do Repositório">
</p>

## 📌 Sobre o Projeto

O **Jokenpô Ultimate** leva o clássico jogo de Pedra, Papel e Tesoura a um nível totalmente insano. Em vez das 3 opções tradicionais (ou das 5 do famoso *Spock/Lagarto*), esta implementação em Python conta com um ecossistema complexo de **21 opções colecionáveis e interativas**.

Cada um dos elementos possui uma hierarquia matemática estrita de forças e fraquezas, gerando centenas de combinações e resultados possíveis a cada rodada. O projeto desafia a lógica algorítmica tradicional para mapear colisões de escolhas sem poluir o código com milhares de estruturas `if/else` repetitivas.

### 🕹️ Funcionalidades Principais:
- **Catálogo de 21 Elementos:** Uma lista massiva de opções interagindo em um ciclo de dominância.
- **Inteligência de Combate:** Resolução automatizada do vencedor com base nas regras de negócio de cada objeto.
- **Tratamento de Strings:** Sistema corrigido para garantir saídas limpas e ortografia impecável durante os anúncios de vitórias (como o elemento *veneno*).
- **Interface via Terminal:** Fluxo dinâmico de entrada de dados, exibição de menus e feedbacks instantâneos para o jogador.

---

## 📐 Engenharia da Lógica: Como funciona?

Mapear 21 opções puramente no "braço" geraria um custo de desenvolvimento gigantesco e um código incompreensível. Para resolver isso de forma elegante, o algoritmo utiliza estruturas de dados indexadas:

*   **Listas e Dicionários:** Mapeamento posicional onde cada elemento conhece exatamente o índice dos objetos que ele vence e dos objetos para os quais ele perde.
*   **Operador Modular ou Varredura de Vetor:** A relação de ganha/perde é calculada baseada na distância circular dos índices dentro da lista, transformando um problema de dezenas de condições em uma verificação matemática simples.

---

## 🛠️ Tecnologias Utilizadas

- **Python 3.x** — Utilizado para estruturar a matriz de regras, lógica do jogo e loops de rodadas.
- **Git & GitHub** — Para controle de versão e hospedagem do portfólio.

---

<p align="center">
  Desenvolvido com muita lógica e estratégia por <a href="https://github.com/YOUTBMAT">Mateus Weiss</a> 🚀
</p>
