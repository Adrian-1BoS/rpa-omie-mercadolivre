# Automação RPA em Ambiente Profissional (ERP + Marketplace)

Este foi o meu primeiro projeto desenvolvido em Python, criado a partir de uma necessidade operacional real logo após estudar os fundamentos de automação com a Hashtag Programação.

## Sobre o Projeto

Trata-se de uma automação **RPA assistida**, desenvolvida em **Python** com as bibliotecas `pyautogui` e `time`, com o objetivo de eliminar gargalos operacionais e acelerar o faturamento de pedidos entre um ERP e um marketplace.

### O que a automação executa:
1. Abre o navegador e acessa simultaneamente o ambiente do ERP e o painel de vendas do marketplace.
2. Localiza o pedido na fila, preenche os dados de transportadora, volumes e frete.
3. Captura o identificador da venda, consulta o pedido no marketplace e extrai o valor total e a quantidade de itens.
4. Calcula o valor unitário do produto e preenche automaticamente na nota/pedido do ERP.
5. Salva o registro e move o card no fluxo Kanban para a próxima etapa.

## Evolução Técnica (v1 vs. v2)

* **Versão 1 (Código disponível neste repositório):** Utiliza mapeamento por coordenadas fixas `(x, y)` na tela, intervalos de espera com `time.sleep` e automação da Calculadora do Windows via atalhos de teclado para calcular.
* **Versão 2 (Histórico de evolução):** Posteriormente, refatorei o fluxo para utilizar **reconhecimento de imagem** com `locateCenterOnScreen`, eliminando a dependência de resolução/posição fixa de janela, além de transferir os cálculos diretamente para o Python. *(Nota: o código-fonte desta segunda versão foi perdido).*

## Contexto e Impacto

A ideia surgiu diante de um alto volume de tarefas manuais que precisavam ser entregues em janelas curtas de tempo. Sem experiência prévia com programação, assisti a uma aula sobre automação e, no dia seguinte, tive a oportunidade de aplicar aquele conhecimento direto na prática.

Escrever esse código foi como escrever um livro: mesmo sendo o meu primeiro contato com a área, a lógica fluía naturalmente para resolver o problema que eu vivia ali na hora. Com o apoio dos colegas de trabalho, esse projeto se tornou uma "virada de chave" para o mundo do desenvolvimento.

A solução reduziu drasticamente o tempo operacional por pedido e demonstrou tamanho potencial de ganho de escala que motivou a diretoria a contratar uma consultoria terceirizada dedicada para expandir a automação na empresa.

## Demonstração

Assista ao funcionamento da automação na prática: [Automacao.mp4](Automacao.mp4)