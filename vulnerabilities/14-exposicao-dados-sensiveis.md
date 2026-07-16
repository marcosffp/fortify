# 14. Exposição de dados sensíveis (Data Exposure)

## Regra de negócio

Nenhuma resposta da API pode incluir campos sensíveis que não são necessários para aquela funcionalidade — como hash de senha, ou dados pessoais de outros usuários que não deveriam ser visíveis naquele contexto (por exemplo, o email de alguém que teve uma nota compartilhada com ele, quando só o nome deveria aparecer). Cada endpoint deve expor exatamente o conjunto mínimo de dados que a funcionalidade exige, nunca o objeto completo internamente usado pelo sistema.

**Cenário que não pode acontecer:** uma listagem/detalhe retorna, sem querer, o hash de senha ou o email completo de uma pessoa, quando a funcionalidade só precisava do nome.

## Por que existe

É comum uma resposta "vazar" o objeto de usuário inteiro (ou associações inteiras) por conveniência, especialmente quando o objeto de resposta é montado incluindo o registro relacionado direto em vez de selecionar campos explicitamente. O resultado é que informação sensível — hash de senha, email, qualquer campo interno — sai pela API mesmo quando ninguém pretendia expô-la, porque nenhuma camada decidiu ativamente quais campos são necessários.

## Como a versão vulnerável quebra a regra

A resposta de leitura de uma nota inclui um bloco com o objeto de usuário do dono quase completo — incluindo o hash de senha — devolvido em toda leitura, mesmo que nenhuma funcionalidade precise dele.

## Como a versão segura garante a regra

A resposta inclui apenas o campo mínimo necessário para a funcionalidade (o nome do dono) — nenhum outro campo do usuário (email, hash de senha, identificador interno) é exposto nesse contexto, porque exibir uma nota não precisa deles.
