# 02. JWT alg confusion / assinatura fraca

## Regra de negócio

O sistema só pode aceitar tokens de autenticação assinados com o algoritmo esperado e com a chave secreta correta. Não pode existir nenhuma forma de um token ser aceito sem assinatura válida, com algoritmo alterado, ou com uma chave diferente da configurada pela aplicação.

**Cenário que não pode acontecer:** um token forjado, sem assinatura real ou com algoritmo trocado, é aceito como válido pela API.

## Por que existe

Bibliotecas de JWT costumam expor, na mesma chamada de decodificação, a opção de verificar (ou não) assinatura e algoritmo. Quando o desenvolvedor decodifica sem fixar o algoritmo esperado, um atacante pode enviar um token com `alg: none` (sem assinatura) ou assinado com uma chave arbitrária, e a biblioteca aceita porque nunca foi instruída a rejeitar. É uma das vulnerabilidades mais comuns em integrações de autenticação via JWT em APIs reais, e permite personificação total de qualquer usuário sabendo apenas o identificador a forjar.

## Como a versão vulnerável quebra a regra

A decodificação do token é feita com a verificação de assinatura e algoritmo desabilitada. Qualquer token — incluindo um forjado com `alg: none` e sem assinatura, ou assinado com uma chave diferente da configurada — é decodificado e aceito como válido, porque a biblioteca nunca foi instruída a rejeitá-lo.

## Como a versão segura garante a regra

A decodificação exige verificação de assinatura habilitada, com o algoritmo esperado fixado explicitamente e a chave secreta configurada da aplicação. Qualquer token com algoritmo diferente, sem assinatura, ou assinado com outra chave falha na decodificação e é rejeitado antes de chegar a qualquer lógica de autenticação.
