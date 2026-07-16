# 08. Revogação/Invalidação de JWT ausente

## Regra de negócio

Quando um usuário faz logout, o token de acesso usado até aquele momento deixa de ser aceito pelo sistema imediatamente — mesmo que ele ainda não tenha expirado pelo tempo normal de validade. Não pode existir uma janela onde um token "deslogado" continue funcionando em qualquer endpoint protegido.

**Cenário que não pode acontecer:** um usuário faz logout, mas o token antigo continua sendo aceito em requisições subsequentes até expirar sozinho.

## Por que existe

JWTs são, por natureza, stateless: uma vez emitido e assinado, o próprio servidor não tem como "apagar" um token que já entregou ao cliente — ele continua criptograficamente válido até o `exp` embutido nele expirar. Se o backend não mantém nenhum registro de quais tokens foram explicitamente revogados, um "logout" vira só um efeito visual no cliente (o token some da tela, mas não do mundo): qualquer cópia do token — capturada antes do logout, esquecida em um dispositivo compartilhado, ou vazada por outro meio — continua servindo como credencial válida até a expiração normal.

## Como a versão vulnerável quebra a regra

O endpoint de logout responde com sucesso, mas não faz nada além disso — não existe nenhum registro de tokens revogados. Qualquer token emitido continua sendo aceito em requisições subsequentes até expirar naturalmente pelo seu próprio tempo de validade, independente de ter passado por um logout.

## Como a versão segura garante a regra

Cada token emitido carrega um identificador único (`jti`). No logout, esse identificador é persistido em uma denylist de tokens revogados, junto com sua data de expiração original. Toda requisição autenticada verifica se o identificador do token está nessa denylist antes de autorizar — se estiver, o token é tratado como inválido, mesmo que sua assinatura e expiração continuem corretas. Registros já expirados por tempo normal podem ser removidos da denylist sem risco, já que seriam rejeitados de qualquer forma pela verificação de expiração do próprio token.
