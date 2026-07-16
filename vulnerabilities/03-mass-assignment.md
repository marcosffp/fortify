# 03. Mass Assignment

## Regra de negócio

Nenhum campo relacionado a permissões (papel do usuário, privilégios administrativos) pode ser definido a partir de dados enviados pelo próprio usuário no cadastro, atualização de perfil, ou em qualquer outra operação. A definição de papel (`user`/`admin`) é uma decisão exclusiva do sistema ou de um administrador já autenticado — nunca do próprio usuário que está se cadastrando ou se atualizando.

**Cenário que não pode acontecer:** um usuário se cadastra normalmente, mas informa no corpo da requisição que seu papel é `admin`, e o sistema aceita essa informação.

## Por que existe

Frameworks que aceitam atribuição em massa de atributos (mass assignment) a partir do corpo da requisição são convenientes, mas perigosos quando o conjunto de campos permitido não é curado explicitamente: qualquer coluna do model vira, por padrão, um vetor de escalonamento de privilégio. Basta o desenvolvedor esquecer de excluir `role` (ou campos equivalentes) da lista de parâmetros aceitos para que um cadastro comum vire uma porta para conta administrativa.

## Como a versão vulnerável quebra a regra

O campo de papel (`role`) está incluído na lista de atributos aceitos a partir do corpo da requisição de cadastro. O valor enviado pelo cliente segue sem alteração até a criação do registro — um atacante que envie `role: "admin"` no cadastro cria a própria conta já como administrador.

## Como a versão segura garante a regra

O campo de papel nunca faz parte da lista de atributos aceitos vindos do cliente — apenas nome, email e senha. O papel de um novo usuário é sempre atribuído explicitamente pelo próprio sistema como `user`, independente do que o corpo da requisição contenha. Alteração de papel para `admin` não existe nesse fluxo; seria uma ação administrativa separada, fora do escopo de auto-cadastro.
