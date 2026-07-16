# 10. Receber o ID do usuário pelo body

## Regra de negócio

Ao criar uma nota (ou qualquer outro recurso pessoal), o sistema nunca deve aceitar um identificador de usuário vindo do cliente para decidir a quem aquele recurso pertence. O dono do recurso recém-criado é sempre, sem exceção, o usuário que está autenticado na requisição.

**Cenário que não pode acontecer:** um usuário cria uma nota informando o ID de outra pessoa como dono, e o sistema aceita, vinculando a nota à vítima (ou permitindo que o atacante se aproprie de um recurso em nome de outro fluxo).

## Por que existe

Na criação de um recurso não existe "posse anterior" para validar — é fácil assumir, por engano, que o próprio cliente pode declarar quem é o dono no momento da criação. Isso abre espaço tanto para vincular recursos a vítimas sem o conhecimento delas (poluindo a conta de outra pessoa) quanto para outros abusos que dependam de o atacante controlar o identificador de dono de um registro recém-criado.

## Como a versão vulnerável quebra a regra

O identificador do dono é aceito como atributo opcional no corpo da requisição de criação, usado apenas como valor padrão — se o cliente enviar um identificador explícito, esse valor prevalece sobre o do usuário autenticado, e o recurso é criado em nome de outra pessoa.

## Como a versão segura garante a regra

O recurso é sempre criado associado ao usuário autenticado, derivado exclusivamente da sessão/token — não existe nenhum atributo aceito do cliente capaz de sobrescrever essa associação, porque o identificador do dono nunca chega a ser lido do corpo da requisição.
