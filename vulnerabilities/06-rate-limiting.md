# 06. Rate Limiting / Brute Force / Lockout ausente

## Regra de negócio

O sistema não pode permitir tentativas ilimitadas de autenticação para uma mesma conta ou a partir da mesma origem em um curto intervalo de tempo. Depois de um número razoável de tentativas malsucedidas, novas tentativas para aquela conta (ou origem) devem ser temporariamente bloqueadas, independente de a senha estar certa ou errada na tentativa seguinte.

**Cenário que não pode acontecer:** um atacante tenta centenas de senhas diferentes para a mesma conta em sequência, sem nenhum tipo de bloqueio ou atraso.

## Por que existe

Sem limite de tentativas, o endpoint de login vira um oráculo de força bruta: um atacante pode testar dicionários inteiros de senhas (ou credenciais vazadas de outros vazamentos, no caso de credential stuffing) contra uma conta específica, ou contra uma origem, até acertar — sem custo, sem atraso e sem deixar rastro que dispare qualquer defesa automática. Rate limiting no endpoint de autenticação é a mitigação padrão (OWASP ASVS, OWASP API Security Top 10) contra esse tipo de ataque.

## Como a versão vulnerável quebra a regra

Nenhum mecanismo de throttling protege o endpoint de autenticação. Cada tentativa é processada isoladamente, sem registrar tentativas anteriores nem aplicar qualquer limite — uma tentativa malsucedida de senha não tem efeito colateral algum sobre a próxima.

## Como a versão segura garante a regra

O endpoint de autenticação aplica limites independentes por origem (IP) e por conta (email) alvo, dentro de uma janela de tempo curta — por exemplo, no máximo 5 tentativas a cada 60 segundos em cada dimensão, para impedir tanto um ataque concentrado numa única origem quanto um ataque distribuído por múltiplos IPs contra uma única vítima. Ao ultrapassar qualquer um dos dois limites, a requisição é rejeitada com `429 Too Many Requests` antes mesmo de chegar à lógica de autenticação.
