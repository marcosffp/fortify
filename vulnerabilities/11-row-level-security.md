# 11. Ausência de Row Level Security (defesa em profundidade)

## Regra de negócio

Mesmo que exista uma falha na camada de aplicação (um desenvolvedor esquece de validar o dono de um recurso em algum endpoint novo), o próprio banco de dados deve impedir que uma consulta retorne dados que não pertencem ao usuário autenticado. A proteção de acesso aos dados existe em mais de uma camada — aplicação e banco — para que um erro em uma camada não signifique exposição total dos dados.

**Cenário que não pode acontecer:** um bug num endpoint novo esquece de filtrar por dono, e mesmo assim, graças a essa segunda camada de proteção, dados de outros usuários não vazam.

## Por que existe

A imensa maioria das falhas de controle de acesso (incluindo a vulnerabilidade 01 — IDOR) tem a mesma causa raiz: uma consulta que deveria filtrar por dono e não filtra. Depender só da aplicação para nunca cometer esse erro é uma aposta arriscada — mais endpoints, mais desenvolvedores, mais chance de uma busca escapar sem o filtro correspondente. Row Level Security (RLS), um recurso nativo de bancos como o PostgreSQL, adiciona uma segunda camada independente do código da aplicação: uma política declarada uma única vez no banco filtra silenciosamente qualquer leitura/escrita que não pertença ao usuário da sessão corrente, não importa que consulta a aplicação tenha montado. É defesa em profundidade — a aplicação continua escopando corretamente o acesso, e o banco garante o mesmo resultado mesmo se a aplicação falhar.

## Como a versão vulnerável quebra a regra

Não existe nenhuma política de Row Level Security no banco — a proteção de acesso depende inteiramente da camada de aplicação. Isso não é um trecho de código inseguro isolado, como nas outras vulnerabilidades; é a ausência completa de uma segunda camada. Qualquer consulta desprotegida (um bug de aplicação futuro, por exemplo) vaza dado de outro usuário sem nenhum obstáculo do lado do banco.

## Como a versão segura garante a regra

O banco de dados tem Row Level Security habilitada nas tabelas sensíveis, com uma política que só permite ler ou gravar uma linha se ela pertencer ao usuário vinculado à sessão corrente da conexão — um identificador de sessão, setado no início de cada requisição autenticada e removido ao final dela. Alguns pontos são essenciais para essa política ser efetiva de verdade:

- A aplicação de fato precisa forçar a política mesmo para a role que é dona das tabelas — bancos como o PostgreSQL isentam por padrão o dono de uma tabela das próprias políticas de RLS.
- A role de banco usada pela aplicação precisa ser não-superusuária — RLS nunca é aplicada a um superusuário, independente da política declarada.
- O dump/schema usado para provisionar novos ambientes (teste, homologação) precisa ser capaz de representar as políticas de RLS, não só a estrutura das tabelas — senão um ambiente novo nasce sem essa segunda camada mesmo com o código da aplicação correto.

Com essas condições satisfeitas, mesmo uma consulta de aplicação que "esqueceu" de filtrar por dono não consegue ler ou alterar uma linha que não pertence ao usuário da sessão — o banco nega antes de a consulta sequer ver essa linha.
