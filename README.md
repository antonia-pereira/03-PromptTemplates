# 👗 VisualSeller Fashion — Prompt Templates

Projeto desenvolvido durante meus estudos práticos de Inteligência Artificial, com o objetivo de compreender o funcionamento de **Prompt Templates utilizando LangChain**.

Este projeto também faz parte da minha evolução técnica para o desenvolvimento do **VisualSeller Fashion**, conectando conceitos de Python, LLMs, LangChain, Prompt Engineering e interfaces com Gradio.

---

## 🎯 Objetivo

Construir uma aplicação capaz de receber informações estruturadas sobre um produto de moda e utilizar um **PromptTemplate** para gerar automaticamente uma descrição comercial.

O usuário informa:

- Produto
- Cor
- Material
- Estilo

Essas informações são inseridas automaticamente em um prompt estruturado antes de serem enviadas ao modelo de IA.

---

## 🧠 Conceito estudado

Neste projeto pratiquei o conceito de **Prompt Templates**.

Em vez de escrever um novo prompt manualmente para cada produto, criamos uma estrutura reutilizável:

Usuário → Dados do produto → PromptTemplate → LangChain → LLM → Descrição

Isso permite criar aplicações de IA mais organizadas, padronizadas e reutilizáveis.

---

## ⚙️ Tecnologias utilizadas

- Python
- LangChain
- OpenAI API
- PromptTemplate
- Gradio
- python-dotenv
- Git
- GitHub

---

## 🚀 Funcionamento

A aplicação recebe os dados do produto através de uma interface desenvolvida com Gradio.

O LangChain utiliza um PromptTemplate para inserir os dados fornecidos pelo usuário em uma estrutura de prompt previamente definida.

Em seguida, o prompt é enviado ao modelo de linguagem, que gera uma descrição comercial do produto.

---

## 🖥️ Interface

![VisualSeller Fashion Prompt Templates](images/prompt-templates.png)

---

## 📚 Aprendizados

Com este projeto pratiquei:

- criação de Prompt Templates;
- utilização de variáveis dentro de prompts;
- integração entre LangChain e modelos da OpenAI;
- criação de Chains;
- uso de variáveis de ambiente;
- integração entre uma aplicação de IA e Gradio;
- organização de um projeto Python;
- versionamento com Git e GitHub.

---

## 🌱 Origem dos estudos

Este projeto faz parte da minha jornada prática de formação em Inteligência Artificial, iniciada a partir dos estudos realizados no programa **Santander / Alura**.

A partir dessa formação, estou aprofundando os conceitos estudados através da construção de projetos práticos e da evolução do **VisualSeller Fashion**.

---

## 🔮 Próximos passos

Este projeto representa uma etapa de aprendizado dentro de uma arquitetura maior.

Os conceitos de Prompt Templates poderão ser utilizados futuramente para estruturar diferentes tarefas de IA no VisualSeller Fashion, permitindo que cada operação utilize instruções específicas e padronizadas.

---

## 👩‍💻 Autora

**Antônia Pereira**

Designer e profissional em formação prática em Engenharia de Inteligência Artificial.

Projeto desenvolvido como parte dos meus estudos de Python, Inteligência Artificial Generativa e desenvolvimento de aplicações com LLMs.