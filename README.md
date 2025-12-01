# DIO Lab - Exemplo de Contribuição Open Source

Este repositório foi criado para servir como exemplo de projeto Open Source
para o lab **"Contribuindo em um Projeto Open Source no GitHub"** da DIO.

## Sobre o projeto

Este projeto é uma pequena biblioteca em Python com funções utilitárias simples:
- `saudar_usuario(nome)`: retorna uma saudação personalizada.
- `somar_numeros(a, b)`: soma dois números.

## Como usar

1. Certifique-se de ter o Python 3 instalado.
2. Clone este repositório:
   ```bash
   git clone https://github.com/SEU_USUARIO/dio-open-source-lab.git
   cd dio-open-source-lab
   ```
3. (Opcional) Crie um ambiente virtual e ative:
   ```bash
   python -m venv .venv
   source .venv/bin/activate  # Linux/macOS
   .venv\Scripts\activate   # Windows
   ```
4. Execute o script de exemplo:
   ```bash
   python src/main.py
   ```

## Como contribuir

1. Faça um **fork** deste repositório.
2. Crie uma **branch** para sua feature ou correção:
   ```bash
   git checkout -b minha-contribuicao
   ```
3. Faça suas alterações (por exemplo, criar uma nova função em `utils.py`).
4. Rode os testes:
   ```bash
   python -m pytest
   ```
5. Faça o commit e push:
   ```bash
   git commit -am "feat: minha contribuição"
   git push origin minha-contribuicao
   ```
6. Abra um **Pull Request**.

## Estrutura do projeto

```text
dio-open-source-lab/
├── LICENSE
├── README.md
├── CONTRIBUTING.md
├── src/
│   ├── __init__.py
│   ├── main.py
│   └── utils.py
└── tests/
    └── test_utils.py
```

## Licença

Este projeto está licenciado sob a licença MIT. Veja o arquivo `LICENSE` para mais detalhes.
