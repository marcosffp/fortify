# 12. Falta de validação de sessão/JWT

Ver [`vulnerabilities/12-validacao-sessao.md`](../../vulnerabilities/12-validacao-sessao.md) para a regra de negócio completa.

## Por que este cenário não tem `app_vulnerable.py`/`app_secure.py`

O documento fonte é explícito: esta regra "não tem uma versão vulnerável demonstrável isoladamente". Não existe um payload de ataque HTTP real que explore a ausência de validação de sessão — o problema não é uma falha *dentro* de um endpoint, é a *ausência de um ponto central* que garanta que todo endpoint futuro nasça protegido. Forçar um par de servidores aqui inventaria uma falha que o `.md` fonte não descreve, o que a skill `vulnerability-scenario` proíbe explicitamente.

Em vez disso, o cenário é documentado como uma comparação de dois padrões de código — o padrão frágil que a regra de negócio evita, e o padrão que a garante por padrão.

## Padrão frágil (opt-in) — o que a regra evita

Cada rota precisa "lembrar" de validar a sessão. Um endpoint novo, adicionado sem essa linha, nasce público por descuido:

```python
@app.get("/profile")
def get_profile():
    token = request.headers.get("Authorization", "").removeprefix("Bearer ").strip()
    payload = decode_token(token)
    if payload is None:
        return jsonify(error="invalid token"), 401
    return jsonify(find_user_by_id(payload["user_id"]))

@app.get("/notes/<int:note_id>")
def get_note(note_id):
    # um desenvolvedor apressado esquece de repetir a checagem acima aqui —
    # a rota funciona normalmente, só que para qualquer um, sem token
    return jsonify(find_note_by_id(note_id))
```

## Padrão seguro por padrão (opt-out) — o que a regra exige

A exigência de sessão válida vive num único ponto central (`before_request` ou decorator aplicado a todas as rotas), e só uma lista explícita de rotas públicas é isenta. Um endpoint novo herda a proteção automaticamente, sem precisar declarar nada:

```python
PUBLIC_ENDPOINTS = {"login", "signup"}

@app.before_request
def require_valid_session():
    if request.endpoint in PUBLIC_ENDPOINTS:
        return None
    token = request.headers.get("Authorization", "").removeprefix("Bearer ").strip()
    if decode_token(token) is None:
        return jsonify(error="invalid token"), 401

@app.get("/profile")
def get_profile():
    return jsonify(find_user_by_id(current_user_id()))

@app.get("/notes/<int:note_id>")
def get_note(note_id):
    # herda a exigência de sessão do before_request — nasce protegido
    return jsonify(find_note_by_id(note_id))
```

A diferença central: no padrão frágil, esquecer uma linha expõe um endpoint. No padrão seguro, seria preciso *adicionar* uma linha (`PUBLIC_ENDPOINTS`) para tornar um endpoint público — o erro de omissão deixa de ser possível.
