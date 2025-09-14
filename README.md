# 📊 Web App de Nomes - IBGE

Este projeto é um **aplicativo em Python** desenvolvido com **Streamlit**, que consome a API pública do **IBGE** para consultar a **frequência de nomes ao longo das décadas** no Brasil.  

A aplicação permite:
- Buscar a frequência de um nome ao longo do tempo.  
- Visualizar os dados em formato de **tabela** e **gráfico de linha**.  
- Explorar informações de maneira simples e interativa diretamente no navegador.  

---

## 🚀 Tecnologias Utilizadas
- [Python 3.9+](https://www.python.org/)  
- [Streamlit](https://streamlit.io/)  
- [Requests](https://docs.python-requests.org/)  
- [Pandas](https://pandas.pydata.org/)  

---

## 📂 Estrutura do Projeto
```
.
├── app.py              # Código principal do Streamlit
├── requirements.txt    # Dependências do projeto
└── README.md           # Documentação do projeto
```

---

## ⚙️ Instalação e Execução

1. Clone este repositório:
   ```bash
   git clone https://github.com/seu-usuario/ibge-nomes-app.git
   cd ibge-nomes-app
   ```

2. Crie e ative um ambiente virtual (opcional, mas recomendado):
   ```bash
   python -m venv venv
   source venv/bin/activate   # Linux/Mac
   venv\Scripts\activate      # Windows
   ```

3. Instale as dependências:
   ```bash
   pip install -r requirements.txt
   ```

4. Execute o app com Streamlit:
   ```bash
   streamlit run app.py
   ```

5. Acesse no navegador:
   ```
   http://localhost:8501
   ```

---

## 📝 Exemplo de Uso
- Abra a aplicação.  
- Digite um nome no campo de busca (ex: `Maria`, `João`, `Leonardo`).  
- Veja a frequência do nome por década em tabela e gráfico.  

---

## 📡 Fontes de Dados
Este app utiliza a API pública do **IBGE**:  
- [API de Nomes (IBGE)](https://servicodados.ibge.gov.br/api/docs/nomes?versao=2)  
- [API de Localidades (IBGE)](https://servicodados.ibge.gov.br/api/docs/localidades)  

---

## 📌 Exemplo de Dependências (`requirements.txt`)
```txt
streamlit
pandas
requests
```

---

## 📄 Licença
Este projeto é de uso livre para estudos e exploração da API do IBGE.  
