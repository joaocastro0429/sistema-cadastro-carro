# Sistema de Cadastro de Carros

Sistema completo de cadastro de carros desenvolvido em Django com interface moderna e responsiva.

## Funcionalidades

- ✅ Cadastro de carros com informações completas
- ✅ Listagem de todos os carros cadastrados
- ✅ Visualização de detalhes de cada carro
- ✅ Edição de carros existentes
- ✅ Exclusão de carros com confirmação
- ✅ Interface moderna e responsiva com Bootstrap 5
- ✅ Painel administrativo do Django

## Campos do Cadastro

- **Marca**: Marca do veículo
- **Modelo**: Modelo do veículo
- **Ano**: Ano de fabricação
- **Cor**: Cor do veículo
- **Placa**: Placa do veículo (única)
- **Chassi**: Número do chassi (único)
- **Tipo de Combustível**: Gasolina, Etanol, Flex, Diesel, Elétrico ou Híbrido
- **Valor**: Valor do veículo em R$

## Instalação

### 1. Clone ou navegue até o diretório do projeto

```bash
cd sistema-cadastro-carro
```

### 2. Crie um ambiente virtual (recomendado)

```bash
python3 -m venv venv
source venv/bin/activate  # No Linux/Mac
# ou
venv\Scripts\activate  # No Windows
```

### 3. Instale as dependências

```bash
pip install -r requirements.txt
```

### 4. Execute as migrações

```bash
python manage.py makemigrations
python manage.py migrate
```

### 5. Crie um superusuário (opcional, para acessar o painel admin)

```bash
python manage.py createsuperuser
```

### 6. Execute o servidor de desenvolvimento

```bash
python manage.py runserver
```

### 7. Acesse o sistema

- **Interface principal**: http://127.0.0.1:8000/
- **Painel administrativo**: http://127.0.0.1:8000/admin/

## Estrutura do Projeto

```
sistema-cadastro-carro/
├── manage.py
├── requirements.txt
├── README.md
├── sistema_cadastro/
│   ├── __init__.py
│   ├── settings.py
│   ├── urls.py
│   ├── wsgi.py
│   └── asgi.py
└── carros/
    ├── __init__.py
    ├── admin.py
    ├── apps.py
    ├── models.py
    ├── views.py
    ├── forms.py
    ├── urls.py
    └── templates/
        └── carros/
            ├── base.html
            ├── lista_carros.html
            ├── detalhe_carro.html
            ├── form_carro.html
            └── confirmar_deletar.html
```

## Uso

### Cadastrar um novo carro

1. Acesse a página inicial
2. Clique em "Cadastrar Novo Carro"
3. Preencha todos os campos do formulário
4. Clique em "Salvar"

### Editar um carro

1. Na lista de carros, clique em "Editar" no card do carro desejado
2. Modifique os campos necessários
3. Clique em "Salvar"

### Visualizar detalhes

1. Na lista de carros, clique em "Ver Detalhes"
2. Você verá todas as informações do carro

### Deletar um carro

1. Na lista de carros ou na página de detalhes, clique em "Deletar"
2. Confirme a exclusão na página de confirmação

## Tecnologias Utilizadas

- **Django 4.2+**: Framework web Python
- **Bootstrap 5**: Framework CSS para interface responsiva
- **Bootstrap Icons**: Ícones para a interface
- **SQLite**: Banco de dados (padrão do Django para desenvolvimento)

## Desenvolvimento

Este projeto foi desenvolvido seguindo as melhores práticas do Django:

- Separação de responsabilidades (MVC)
- Formulários com validação
- Templates reutilizáveis
- URLs organizadas
- Modelo de dados bem estruturado

## Licença

Este projeto é de código aberto e está disponível para uso livre.

