# 13. Race Condition / TOCTOU

## Regra de negócio

Operações concorrentes sobre o mesmo recurso não podem violar uma regra de negócio que dependa de um estado agregado — por exemplo, um limite de compartilhamentos simultâneos por nota. Não pode existir uma janela de tempo entre "verificar se a ação é permitida" (contar quantos compartilhamentos já existem) e "executar a ação" (gravar um novo compartilhamento) que duas requisições simultâneas possam atravessar ao mesmo tempo, cada uma vendo o estado anterior ao commit da outra.

**Cenário que não pode acontecer:** o sistema permite compartilhar uma nota com no máximo 3 pessoas, mas duas (ou mais) requisições de compartilhamento simultâneas fazem o limite ser ultrapassado para 4 ou mais.

## Por que existe

"Check-then-act" sem sincronização é um dos bugs de concorrência mais comuns e mais fáceis de esquecer em APIs REST: o código lido isoladamente parece correto (lê o estado, valida, grava), mas sob duas requisições paralelas cada uma lê o estado *antes* de a outra gravar, então ambas passam na validação e a regra de negócio acaba sendo violada. Diferente da maioria das vulnerabilidades desta lista, esta não depende de um atacante malicioso: mesmo dois usuários legítimos clicando "compartilhar" quase ao mesmo tempo (ou um cliente disparando requisições em paralelo) podem acionar o bug.

## Como a versão vulnerável quebra a regra

A gravação da ação (criar um compartilhamento) acontece sem nenhum lock sobre o recurso. O limite é aplicado só por uma validação que conta o estado atual antes de gravar — uma leitura seguida de uma escrita, cada uma em sua própria transação implícita. Duas (ou mais) requisições concorrentes podem executar a leitura antes de qualquer uma delas commitar a própria escrita, então todas veem uma contagem abaixo do limite e todas passam na validação — o limite acaba sendo ultrapassado.

## Como a versão segura garante a regra

A verificação e a escrita são envolvidas em uma transação com lock explícito sobre o registro pai (por exemplo, um `SELECT ... FOR UPDATE`). Qualquer requisição concorrente que também tente adquirir esse lock no mesmo recurso bloqueia até a primeira transação commitar (ou fazer rollback). Quando a segunda requisição finalmente adquire o lock, a validação já enxerga a contagem atualizada — incluindo a gravação recém-commitada pela primeira —, então o limite é respeitado mesmo sob concorrência real.
