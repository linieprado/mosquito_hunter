# 🦟 Mosquito Hunter

## 🎮 Descrição
**Mosquito Hunter** é um jogo educativo desenvolvido em **Python** com a biblioteca **PgZero**, onde o jogador deve eliminar mosquitos clicando neles.  
O jogo possui **três fases**, com dificuldade progressiva, e foi criado para ensinar conceitos básicos de lógica, eventos e animação em jogos.

---

## 🕹️ Características do Jogo

- 🌤️ **Cenário:** céu azul com nuvens em movimento.  
- 🐜 **Objetivo:** clicar nos mosquitos para eliminá-los.  
- 🧩 **Fases:**
  1. 2 mosquitos lentos  
  2. 5 mosquitos médios  
  3. 7 mosquitos rápidos  
- 🔊 **Sons e música:**
  - Música de fundo no menu e durante o jogo  
  - Som de impacto ao acertar um mosquito  
- 🖱️ **Controles:**
  - Clique nos mosquitos para eliminá-los  
  - Botão **Voltar** para retornar ao menu principal  
  - Botão **Sair** no menu principal encerra o jogo  
- 🏁 **Tela final:** mostra a mensagem *“Uauu, mosquitos eliminados!”*  

---

## ⚙️ Tecnologias utilizadas
- **Python 3.10+**  
- **PgZero**  
- Bibliotecas padrão: `math`, `random` e exceção permitida `pygame.Rect`

---

## ▶️ Como executar

1. **Instale o PgZero**:
   ```bash
   pip install pgzero
   ```

2. **Certifique-se de que a estrutura do projeto está assim:**
   ```
   mata_mosquito/
   │  mosquito_hunter.py
   │  README.md
   │
   ├─images/
   ├─sounds/
   └─music/
   ```

3. **Execute o jogo**:
   ```bash
   pgzrun mosquito_hunter.py
   ```

4. **Divirta-se!**
   - Clique em **Iniciar** para jogar  
   - Clique nos mosquitos para eliminá-los  
   - Use **Voltar** para retornar ao menu  
   - Clique em **Sair** para encerrar o jogo  

---

## 👨‍🏫 Objetivo educacional
Este projeto foi desenvolvido com foco didático para ensinar:
- Eventos e interatividade com o mouse  
- Animação de sprites  
- Controle de estados do jogo (menu, jogando, fim)  
- Manipulação de sons e música  
- Lógica de fases e aumento de dificuldade  
