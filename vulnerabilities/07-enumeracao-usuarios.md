# 07. Enumeração de usuários

## Regra de negócio

A resposta do sistema para "email não cadastrado" e para "email cadastrado, mas senha errada" precisa ser idêntica — mesma mensagem, mesmo código de status, mesmo tempo de resposta aproximado. Nenhuma diferença perceptível entre esses dois casos pode existir, em nenhum fluxo (login, recuperação de senha, cadastro).

**Cenário que não pode acontecer:** um atacante consegue descobrir quais emails estão cadastrados no sistema só observando diferenças nas respostas de erro.

## Por que existe

Mensagens de erro específicas ("usuário não encontrado" vs. "senha incorreta") parecem uma boa experiência de usuário, mas dão a um atacante um oráculo gratuito para enumerar contas válidas em massa — o primeiro passo de campanhas de credential stuffing e phishing direcionado. A diferença pode vir da mensagem, do código HTTP, ou até do tempo de resposta (uma consulta que falha mais cedo quando o email não existe tende a ser mais rápida que uma que chega a comparar a senha).

## Como a versão vulnerável quebra a regra

O sistema levanta erros distintos para "email não encontrado" e "senha incorreta", e cada erro é traduzido em uma mensagem e um código HTTP diferentes (por exemplo, `404` vs. `401`). Um atacante consegue distinguir os dois casos só observando a resposta, sem precisar de nenhuma outra informação.

## Como a versão segura garante a regra

O sistema levanta um único erro genérico de credenciais inválidas para os dois casos. Quando o email não existe, ainda assim é executada uma comparação de senha contra um hash "isca", consumindo um tempo equivalente ao de uma comparação real — evitando que a ausência dessa etapa vaze a diferença por tempo de resposta. A resposta é sempre a mesma mensagem e o mesmo status HTTP, independente do motivo real da falha.
