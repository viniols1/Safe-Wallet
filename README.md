# Safe-Wallet 🛡️

O **Safe-Wallet** é um sistema de gerenciamento financeiro pessoal desenvolvido em Python, focado em simplicidade, organização de dados e segurança. Este projeto foi desenvolvido por Vinicius Oliveira Silva como parte do portfólio de estudos em Análise e Desenvolvimento de Sistemas na Universidade Mackenzie.

## 📌 Funcionalidades
O sistema opera via terminal e permite um controle total sobre o fluxo de caixa:
* **Registro de Transações**: Entrada de descrições, valores (positivos para ganhos, negativos para gastos), categorias e datas.
* **Persistência de Dados**: Uso de SQLite para garantir que as informações permaneçam salvas permanentemente no arquivo `wallet.db`.
* **Extrato Detalhado**: Listagem de todas as movimentações com identificadores únicos (IDs) para rastreabilidade.
* **Cálculo de Saldo Automático**: Processamento em tempo real do saldo total disponível.
* **Gestão de Registros**: Possibilidade de remover transações específicas através do ID.
* **Tratamento de Datas**: Flexibilidade no input de datas no formato brasileiro (DD/MM/AAAA) com conversão automática.

## 🛠️ Tecnologias Utilizadas
* **Linguagem**: Python 3.
* **Banco de Dados**: SQLite3 (nativo do Python).
* **IDE**: Visual Studio Code.

## 📂 Estrutura do Projeto
O projeto segue o princípio de **Separação de Responsabilidades**:
* `main.py`: Gerencia a interface com o usuário e o fluxo do menu.
* `banco_dados.py`: Contém todas as funções de comunicação direta com o banco de dados SQL.
* `wallet.db`: Arquivo de banco de dados onde os registros são armazenados.

## 🔒 Boas Práticas e Segurança
Como entusiasta da área de **Cibersegurança**, apliquei os seguintes conceitos:
* **Prevenção contra SQL Injection**: Uso de consultas preparadas (`?`) para sanitização de inputs.
* **Tratamento de Exceções**: Uso de blocos `try/except` para evitar quebras do sistema por entradas inválidas.
* **Integridade de Dados**: Uso de chaves primárias com `AUTOINCREMENT` para garantir a unicidade de cada registro.

## 🚀 Como Executar
1. Certifique-se de ter o Python instalado.
2. Salve os arquivos `main.py` e `banco_dados.py` na mesma pasta.
3. No terminal, execute:
   ```bash
   python main.py

## 👤 Desenvolvimento
Desenvolvido por *Vinicius Oliveira* Desenvolvedor de Sistemas