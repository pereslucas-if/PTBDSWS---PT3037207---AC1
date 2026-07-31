from flask import (
    Flask,
    request,        # Guarda as informações trazidas pelo navegador do usuário como IP, qual navegador está sendo utilizado, dados de formulários, etc.
    make_response,  # Serve pra montar uma resposta HTTP customizada
    redirect,       # Redirecionar o usuário
    abort           # Interromper e mandar pro 404
)

app = Flask(__name__)

# 1. Rota Principal
@app.route('/') #Raiz
def index():
    return '<h1>Hello World!</h1><h2>Disciplina PTBDSWS</h2>'

# 2. Rota Dinâmica
@app.route('/user/<name>') # <> é um componente dinâmico e ta dizendo que tudo o que vier depois de "/user/" deve ser capturado
def user(name):
    return f'<h1>Hello, {name}!</h1>'

# 3. Contexto da Requisição (Lê o navegador/User-Agent do usuário)
@app.route('/contextorequisicao')
def contexto_requisicao():
    user_agent = request.headers.get('User-Agent') # O headers pega o cabeçalho que o navegador enviou
    return f'<p>Your browser is {user_agent}</p>'

# 4. Código de Status Diferente (Retorna erro 400 Bad Request)
# Por padrão o flask manda o codigo 200 quando retorna um texto
@app.route('/codigostatusdiferente')
def codigo_status_diferente():
    return '<h1>Bad request</h1>', 400 # Caso algo de errado, o sistema envia ao navegador que deu algo de errado com a requisição

# 5. Objeto de Resposta (Criando uma resposta customizada com Cookie)
@app.route('/objetoresposta')
def objeto_resposta(): # Pega o HTML e encapsula ele, dessa forma podemos modifica-lo ante sdele ser enviado ao navegador
# Aqui nos anexamos um cookie que tera uma chave apelidade da answer com o valor 42
    response = make_response('<h1>This document carries a cookie!</h1>')
    response.set_cookie('answer', '42')
    return response

# 6. Redirecionamento (Redireciona para o site do IFSP)
@app.route('/redirecionamento')
def redirecionamento():
    return redirect('https://ptb.ifsp.edu.br/')

# 7. Abortar (Força um erro 404 Not Found)
@app.route('/abortar')
def abortar():
    abort(404)

if __name__ == '__main__': # O seridor é atualizado automaticamente
    app.run(debug=True)