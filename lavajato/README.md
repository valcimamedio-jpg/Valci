# Lava-Jato Controle

Sistema simples para lava-jato. Funciona inteiro no navegador, sem internet, sem servidor e sem mensalidade.

## Online (Supabase + Vercel)

Endereço: **https://valcilavajato.vercel.app**

- **Login do dono:** no primeiro acesso, clique em "Criar o login do dono" (e-mail e senha). Esse login vê tudo.
- **Login dos lavadores:** o dono cria em **Ajustes → Acessos** (usuário e senha). O lavador só vê: registrar o carro do dia, observações, fotos de antes/depois/observação pela câmera e as próprias comissões.
- **Esqueci minha senha:** o dono recebe um link por e-mail. A senha do lavador é trocada pelo dono em Ajustes → Acessos ("Nova senha"). Qualquer um logado pode trocar a própria senha.
- Os dados ficam no Supabase (tabela `lavajato_dados`), as fotos no bucket privado `fotos`. Os carros registrados pelos lavadores entram sozinhos no sistema do dono, com o pagamento "A definir".
- Para levar os dados do computador para a nuvem: no arquivo antigo, **Ajustes → Baixar backup**; no site, **Ajustes → Restaurar backup**.

## Como instalar no computador

1. Baixe o arquivo **`LavaJato.html`** (desta pasta) e salve numa pasta fixa, por exemplo `Documentos\LavaJato`.
2. Dê dois cliques nele. Ele abre no Chrome ou no Edge.
3. Para ficar com cara de programa: no Chrome, menu ⋮ → **Transmitir, salvar e compartilhar → Criar atalho** → marque **Abrir como janela**. Vai aparecer um ícone na área de trabalho.
4. Use sempre o **mesmo navegador** e o **mesmo arquivo**. Os dados ficam guardados nesse navegador, neste computador.
5. Toda semana vá em **Ajustes → Baixar backup** e guarde o arquivo num pendrive ou no Google Drive.

Na primeira vez ele abre com **dados de exemplo**. Clique em **Apagar exemplos e começar** quando quiser usar de verdade.

## O que ele faz

| Aba | Função |
|---|---|
| **Hoje** | Dar entrada no carro (placa, nome, telefone, carro, serviço, valor, pagamento, lavador). Botão **Pago / Não pago** em cada carro (verde ou vermelho, clique para trocar) e total que falta receber. Mostra carros do dia, faturamento, comissão de cada lavador, material gasto e o que sobrou. Se a placa já existe, puxa os dados do cliente sozinho. |
| **Conveniência** | Comandas por cliente: abre com placa, nome e telefone (puxa sozinho se a placa já existe), clica nos produtos para lançar, ajusta quantidade e fecha com forma de pagamento, desconto e troco. Cadastro de produtos com preço de venda, custo e estoque (baixa sozinho ao fechar). Relatório de vendas, lucro e mais vendidos. Na aba Hoje, o botão **Comanda** em cada carro abre a comanda daquele cliente. |
| **Lavagens** | Histórico por período, totais por forma de pagamento e por dia, ticket médio. Exporta planilha CSV (abre no Excel). |
| **Clientes** | Cada cliente tem os dias para voltar (10, 15…) e a **data do alerta**, que é preenchida sozinha a cada lavagem e pode ser mudada à mão. 🟢 Em dia · 🟡 chegando (3 dias antes, ajustável) · 🔴 passou da data. Botão de **WhatsApp** com a mensagem pronta. |
| **Estoque** | Produtos (shampoo, pretinho, cera…), entrada quando compra, saída quando usa. Saldo, aviso de "Comprar" abaixo do mínimo, consumo e custo por período. |
| **Comissões** | Cadastro dos lavadores e fechamento por período: carros, total lavado e comissão a pagar (30%, ajustável). A porcentagem fica gravada em cada lavagem. |
| **Ajustes** | Nome do lava-jato, % da comissão, prazo padrão de retorno, tabela de serviços e preços, backup e restaurar. |

## Código

- `app.html`: código-fonte (HTML, CSS e JS num único arquivo).
- `build.sh`: gera o `LavaJato.html` a partir do código-fonte.
