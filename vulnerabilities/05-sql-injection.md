# 05. SQL Injection

## Regra de negócio

Qualquer funcionalidade de busca ou filtro (como buscar notas por palavra-chave) deve tratar a entrada do usuário estritamente como dado de comparação, nunca como parte executável de uma consulta ao banco. Não pode ser possível, através de um termo de busca, alterar o comportamento da consulta, extrair dados que não pertencem ao usuário, ou causar erro que revele detalhes da estrutura do banco.

**Cenário que não pode acontecer:** um usuário digita um termo de busca especialmente construído e consegue ver notas de outros usuários, ou provocar um erro que exponha informações do banco de dados.

## Por que existe

SQL Injection continua sendo uma das falhas mais comuns e mais graves em APIs reais — qualquer ponto onde entrada do usuário chega a uma query sem passar por um parâmetro vinculado (bind parameter) é uma porta para ler, alterar ou apagar dados fora do escopo pretendido, incluindo dados de outros usuários. Em aplicações com ORM, o risco concreto não é usar o ORM — é abandoná-lo pontualmente com interpolação de string dentro de uma cláusula de busca, algo que costuma parecer inofensivo em uma funcionalidade de busca "simples".

## Como a versão vulnerável quebra a regra

O termo de busca é interpolado diretamente na string da consulta, sem nenhum parâmetro vinculado. Isso permite dois ataques através do mesmo campo: um termo como `x') OR (1=1) --` fecha a condição original e injeta uma condição sempre verdadeira, fazendo a busca retornar registros de qualquer usuário, não só do dono; e um termo tão simples quanto uma aspa simples já quebra a sintaxe da consulta, provocando um erro que expõe a query literal e a mensagem bruta do banco.

## Como a versão segura garante a regra

O termo de busca é sempre passado como parâmetro vinculado (bind parameter) para a consulta, nunca interpolado na string SQL. O banco recebe o termo como valor de comparação, nunca como texto de comando — não existe forma de um termo alterar a estrutura da consulta, independente do que ele contenha. Caracteres especiais de wildcard (`%`/`_`) são escapados para serem tratados como texto literal na comparação, não como curinga — uma garantia adicional de comportamento correto da busca, não substituta da proteção contra injeção que já vem do bind parameter.
