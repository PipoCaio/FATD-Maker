# FATD-Maker (v2.0)

O **FATD-Maker** é uma aplicação desktop híbrida desenvolvida para automatizar e padronizar a geração de formulários do Fato de Conseqüência Administrativa Direta (FATD), otimizando rotinas administrativas com foco em integridade de dados e excelente experiência de usuário (UX).

---

## Funcionalidades Principais (v2.0)
- **Barra de Pesquisa Dinâmica:** Filtragem em tempo real de militares cadastrados usando programação funcional (`.filter()`).
- **Arquitetura Tolerante a Falhas:** Sistema robusto de captura de exceções com persistência de diagnósticos em `fatd_maker.log`.
- **UX/UI Moderna:** Notificações flutuantes personalizadas (Toasts) substituindo alertas nativos do navegador.
- **Armazenamento Seguro:** Persistência local de dados (`localStorage`) isolada em diretório oculto do sistema (`AppData`).

---

## Tecnologias Utilizadas
- **Back-end:** Python 3, Pywebview, Docxtpl (Mapeamento de templates `.docx`)
- **Front-end:** HTML5, CSS3 (Variáveis nativas e animações fluidas), JavaScript Vanilla (ES6+)
- **Testes de Software:** Pytest (Garantia de integridade da API)

---

## Como Rodar os Testes Automatizados

Este projeto foi construído seguindo boas práticas de engenharia de software, contando com testes automatizados para validar o motor de renderização de documentos.

1. Instale o Pytest:
   ```bash
   pip install pytest
   ```
2. Execute a suíte de testes na pasta raiz do projeto:
    ```bash
    pytest
    ```

