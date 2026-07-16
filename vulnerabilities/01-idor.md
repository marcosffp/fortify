# 01. IDOR (Insecure Direct Object Reference)

## Regra de negócio

Um usuário só pode visualizar, editar ou excluir as próprias notas. Nenhuma operação sobre uma nota pode ser concluída se o usuário autenticado não for o dono do recurso — mesmo que ele saiba ou consiga adivinhar o identificador da nota de outra pessoa. A identidade do dono nunca pode ser assumida a partir de algo que o cliente envie (como um ID na URL ou no corpo da requisição); ela é sempre derivada da sessão autenticada.

**Cenário que não pode acontecer:** usuário A troca o ID na requisição e consegue ler, editar ou apagar uma nota do usuário B.

## Por que existe

IDs sequenciais (ou previsíveis) em URLs de API são triviais de enumerar. Se o backend confia que "quem tem o ID pode acessar o recurso", qualquer usuário autenticado — sem precisar de nenhuma técnica sofisticada, só trocando um número na URL — consegue ler, alterar ou apagar dados de qualquer outra conta. É uma das vulnerabilidades mais comuns e mais graves em APIs REST porque não exige nenhuma exploração complexa, só a ausência de uma checagem de posse.

## Como a versão vulnerável quebra a regra

O recurso é resolvido buscando diretamente pelo ID recebido na requisição, sem nenhuma relação com o usuário autenticado — qualquer ID de nota existente é resolvido, seja ela do usuário autenticado ou de outra pessoa. Ler, editar ou apagar funcionam para qualquer nota, de qualquer dono, bastando saber (ou adivinhar) o identificador.

## Como a versão segura garante a regra

O recurso é sempre resolvido dentro do conjunto de notas que pertencem ao usuário autenticado — nunca por uma busca global pelo ID. Se o ID pertence a outra pessoa (ou não existe), o resultado é o mesmo: recurso não encontrado, sem distinguir "não existe" de "não é seu" — o que evita, inclusive, que a resposta vaze a existência de uma nota de outro usuário.
