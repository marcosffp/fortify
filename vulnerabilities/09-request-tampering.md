# 09. Request Tampering (confiar em dados sensíveis do cliente)

## Regra de negócio

Qualquer informação que define "de quem é" um recurso, ou "quem pode fazer o quê" — como o ID do dono de uma nota, ou o papel de um usuário — nunca pode ser aceita a partir do que o cliente envia na requisição (seja na URL, no corpo, ou em qualquer parâmetro). Essas informações são sempre derivadas do que o servidor já sabe sobre a sessão autenticada.

**Cenário que não pode acontecer:** um usuário edita uma nota e envia no corpo da requisição um ID de dono diferente do seu, fazendo o sistema aceitar essa mudança de posse.

## Por que existe

Campos que definem posse ou permissão nunca deveriam ser inputs do cliente — são decisões do servidor. Quando um endpoint de atualização aceita qualquer atributo do model sem uma lista explícita de campos permitidos, um campo como o ID do dono vira mais um vetor de ataque: o cliente não precisa "invadir" nada, só editar um recurso que já tem acesso legítimo e incluir um campo extra no corpo da requisição para reatribuir a posse dele.

## Como a versão vulnerável quebra a regra

O campo que identifica o dono do recurso está incluído na lista de atributos aceitos a partir do corpo de uma requisição de atualização. Qualquer valor enviado pelo cliente é aplicado diretamente, permitindo reatribuir a posse do recurso mesmo numa edição feita pelo dono legítimo.

## Como a versão segura garante a regra

O campo que identifica o dono nunca faz parte da lista de atributos aceitos vindos do cliente numa atualização — é descartado silenciosamente antes de chegar a qualquer camada de negócio. Não existe caminho para o cliente alterar a posse de um recurso através desse endpoint.
