# 04. XSS Stored

## Regra de negócio

Tudo que um usuário escreve (título, conteúdo da nota, qualquer campo de texto livre) deve ser tratado como dado, nunca como código executável quando exibido para outro usuário — incluindo o próprio dono, em outra sessão. Nenhuma parte da interface pode renderizar conteúdo de nota de forma que scripts embutidos no texto sejam executados no navegador.

**Cenário que não pode acontecer:** um usuário salva uma nota com um script embutido no conteúdo, e esse script é executado quando a nota é exibida (por ele mesmo ou por outra pessoa).

## Por que existe

XSS Armazenado (Stored XSS) é uma das vulnerabilidades mais impactantes em aplicações que exibem conteúdo gerado por usuário: diferente do XSS refletido, o payload malicioso fica persistido no banco e é servido para toda visualização futura da nota, atingindo qualquer sessão que a renderize — inclusive a do próprio autor, em outro navegador, ou a de um admin que audite o conteúdo. Um script injetado com sucesso roda com os mesmos privilégios da página, podendo roubar o token de autenticação armazenado no navegador, executar ações em nome da vítima ou exfiltrar dados de outras notas visíveis na tela. Frameworks modernos de UI escapam HTML por padrão em qualquer interpolação de texto — o risco concreto não é a interpolação padrão, é abandoná-la pontualmente para inserir HTML bruto no DOM, um padrão que costuma ser introduzido por engano ao tentar "permitir formatação" no conteúdo do usuário.

## Como a versão vulnerável quebra a regra

O título e o conteúdo da nota são inseridos no DOM como HTML bruto, sem passar pelo escape padrão de texto. Qualquer markup salvo pelo usuário é interpretado literalmente, incluindo atributos de evento (`onerror`, `onload` etc.) que o navegador executa assim que o elemento é inserido ou falha ao carregar.

## Como a versão segura garante a regra

O mesmo título e conteúdo são exibidos por interpolação de texto padrão, que escapa automaticamente qualquer caractere especial de HTML antes de inserir o valor no DOM. O conteúdo de uma nota nunca é interpretado como markup — um `<img onerror="...">` salvo por um usuário é exibido como texto literal na tela, e o navegador nunca chega a criar o elemento nem a disparar o handler.
