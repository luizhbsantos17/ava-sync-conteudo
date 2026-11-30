# Importa o módulo http.server que contém classes para criar servidores HTTP
from http.server import HTTPServer, BaseHTTPRequestHandler
# Importa o módulo json para converter dicionários em formato JSON
import json

# Define a classe que vai manipular as requisições HTTP
class ProdutoHandler(BaseHTTPRequestHandler):
    """
    Esta classe herda de BaseHTTPRequestHandler e sobrescreve o método do_GET
    para tratar requisições do tipo GET
    """
    
    def do_GET(self):
        """
        Método chamado automaticamente quando o servidor recebe uma requisição GET
        """
        
        # Verifica se a URL requisitada é exatamente "/api_dados_produto.html"
        if self.path == "/api_dados_produto.html":
            
            # Define o código de status da resposta como 200 (OK)
            self.send_response(200)
            
            # Define o cabeçalho Content-Type como application/json
            # Isso informa ao cliente que estamos enviando dados no formato JSON
            self.send_header('Content-type', 'application/json')
            
            # Finaliza o cabeçalho da resposta
            self.end_headers()
            
            # Cria um dicionário com dados fictícios de um produto
            dados_produto = {
                "id": 12345,                    # Número de identificação do produto
                "nome": "Smartphone X Pro",     # Nome do produto
                "preco": 2999.99,               # Preço em reais
                "categoria": "Eletrônicos",     # Categoria do produto
                "estoque": 150,                 # Quantidade em estoque
                "disponivel": True,             # Se o produto está disponível
                "descricao": "Smartphone com tela de 6.5 polegadas, 256GB de armazenamento e câmera de 108MP",
                "fornecedor": {                  # Dicionário aninhado com dados do fornecedor
                    "nome": "TechSupplier Ltda",
                    "cnpj": "12.345.678/0001-90"
                },
                "avaliacoes": [                  # Lista de avaliações
                    {"usuario": "João", "nota": 5, "comentario": "Excelente produto!"},
                    {"usuario": "Maria", "nota": 4, "comentario": "Muito bom, mas caro"}
                ]
            }
            
            # Converte o dicionário para uma string JSON
            # O parâmetro indent=2 formata o JSON com indentação para ficar mais legível
            json_resposta = json.dumps(dados_produto, indent=2, ensure_ascii=False)
            
            # Envia o JSON como resposta (converte para bytes com encoding UTF-8)
            self.wfile.write(json_resposta.encode('utf-8'))
            
        else:
            # Se a URL não for a esperada, retorna erro 404 (Não encontrado)
            self.send_response(404)
            self.send_header('Content-type', 'text/plain')
            self.end_headers()
            
            # Mensagem de erro simples
            self.wfile.write(b'Erro 404: Pagina nao encontrada')

# Função principal que inicia o servidor
def main():
    """
    Função que configura e inicia o servidor HTTP na porta 80
    """
    
    # Define o endereço do servidor: localhost na porta 80 (padrão para HTTP)
    endereco = ('localhost', 80)
    
    # Cria uma instância do servidor HTTPServer
    # Passa o endereço e a classe que vai tratar as requisições
    servidor = HTTPServer(endereco, ProdutoHandler)
    
    # Mensagem informando que o servidor está rodando
    print("Servidor HTTP rodando em http://localhost/api_dados_produto.html")
    print("Pressione Ctrl+C para parar o servidor")
    
    try:
        # Mantém o servidor rodando continuamente (loop infinito)
        # Serve requisições até que o servidor seja interrompido
        servidor.serve_forever()
        
    except KeyboardInterrupt:
        # Se o usuário pressionar Ctrl+C, interrompe o servidor
        print("\nServidor interrompido pelo usuario")
        
    finally:
        # Fecha o servidor para liberar a porta
        servidor.server_close()

# Verifica se o script está sendo executado diretamente (não importado como módulo)
if __name__ == "__main__":
    main()