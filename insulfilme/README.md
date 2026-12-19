# 3K Insulfilme

Sistema de controle para loja de insulfilme: entrada dos carros, clientes com alerta de retorno, estoque de material, comissão dos aplicadores (porcentagem editável por aplicador e padrão) e acesso próprio para cada aplicador registrar o serviço com fotos de antes e depois.

Totalmente separado de qualquer outro sistema: banco de dados próprio no Supabase e site próprio na Vercel.

- No primeiro acesso, o dono cria o próprio login (e-mail e senha).
- Em Ajustes, o dono cria o acesso de cada aplicador.
- Em Comissões, o dono define a porcentagem de cada aplicador (em branco = comissão padrão).

`./build.sh` gera `index.html` a partir de `app.html`.
