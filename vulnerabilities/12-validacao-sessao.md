# 12. Falta de validação de sessão/JWT

## Regra de negócio

Nenhum endpoint que retorna, cria, altera ou exclui dado de usuário pode funcionar sem uma sessão autenticada válida. A regra padrão do sistema é: tudo é protegido, a menos que esteja explicitamente marcado como público (como cadastro e login). Não pode existir a possibilidade de um novo endpoint "nascer" desprotegido por esquecimento — a exigência de autenticação precisa ser o comportamento padrão, e a exceção (rota pública) é que precisa ser declarada explicitamente.

**Cenário que não pode acontecer:** uma nova funcionalidade é adicionada e, por descuido, fica acessível sem login, expondo dados que deveriam ser privados.

## Por que existe

Um modelo de segurança onde cada endpoint precisa "lembrar" de adicionar autenticação (opt-in) falha silenciosamente: basta um desenvolvedor esquecer uma linha em um endpoint novo para expor dado privado sem que nada acuse o erro em code review ou em produção — o endpoint simplesmente funciona, só que para qualquer um. O padrão recomendado (OWASP ASVS, "secure by default") é o oposto: autenticação é o comportamento herdado por padrão, e a rota pública é que exige uma declaração explícita e visível, tornando qualquer exceção fácil de auditar.

## Como a regra é garantida por padrão

Esta regra não tem uma versão vulnerável demonstrável isoladamente: todo endpoint da aplicação herda, de um ponto único e central, a exigência de autenticação incondicional, antes de qualquer outra lógica. Toda rota nova — presente ou futura — recebe essa exigência automaticamente, sem precisar declarar nada. A exceção (uma rota pública, como cadastro ou login) exige uma declaração explícita e isolada no endpoint específico, visível e fácil de revisar. Isso garante que um endpoint novo nunca "nasce" desprotegido por esquecimento — a exigência de autenticação é o padrão herdado, e a rota pública é que precisa ser declarada.

A revogação de token (vulnerabilidade 08) reforça essa garantia: como a verificação de token revogado vive dentro da própria checagem de autenticação central, qualquer endpoint novo herda automaticamente também a proteção contra token revogado, sem esforço adicional.
