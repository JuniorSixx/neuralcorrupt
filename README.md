# 🌌 NEURAL CORRUPT

## 📋 Sobre o Projeto

Sistema de "otimização" do Windows desenvolvido para fins educacionais e testes em ambientes controlados (máquinas virtuais). O projeto simula um otimizador legítimo (Windows Optimizer v2.0) que executa operações de criptografia em arquivos do usuário.

## ⚠️ AVISO IMPORTANTE

**USE APENAS EM MÁQUINAS VIRTUAIS PARA ESTUDOS!**

Este projeto é destinado exclusivamente para:
- Aprendizado em cibersegurança
- Testes em ambientes controlados
- Pesquisa educacional

## 🛠️ Funcionalidades

- **Interface Falsa**: Simula Windows Optimizer v2.0 (otimizador legítimo)
- **Sistema Neural**: Executa Neural Corrupt em background
- **Criptografia XOR**: Algoritmo proprietário para "otimização" de arquivos
- **Infecção Geral**: Se espalha por múltiplas pastas do usuário
- **Recuperação**: Sistema de restauração automática
- **Proteções**: Não afeta arquivos do sistema operacional

## 📁 Estrutura do Projeto

```
├── windows_optimizer.bat    # Interface falsa (Windows Optimizer v2.0)
├── neural_corrupt.py        # Sistema Neural Corrupt (real)
└── README.md               # Documentação completa
```

## 🚀 Como Usar

### 1. Preparação
- Instale Python na VM
- Crie arquivos de teste (.txt) em Desktop, Documentos, Downloads

### 2. Execução
- Clique no `windows_optimizer.bat` (interface falsa)
- Observe as mensagens de "otimização" (Windows Optimizer v2.0)
- Sistema Neural Corrupt executa em background
- Arquivos ficam com extensão `.OPTIMIZED`

### 3. Recuperação
```bash
py neural_corrupt.py --decrypt
```

## 🛡️ Proteções Implementadas

- **Pastas Proibidas**: Windows, Program Files, System32
- **Arquivos Protegidos**: neural_, foto., windows_, COMO_USAR
- **Extensões Alvo**: .txt, .doc, .pdf, .jpg, .png, .mp3, .mp4, .zip, .rar, .xlsx, .pptx

## 🔧 Tecnologias Utilizadas

- **Python 3**: Linguagem principal
- **Bibliotecas Nativas**: os, sys, base64, hashlib, time
- **Batch Scripting**: Interface de usuário
- **XOR Encryption**: Algoritmo de criptografia

## 📈 Aprendizados

- Fundamentos de criptografia XOR
- Manipulação de arquivos em Python
- Técnicas de ofuscação e stealth
- Desenvolvimento de ferramentas de segurança
- Boas práticas em ambientes controlados

## 🔗 Links do Desenvolvedor

- **LinkedIn**: [Marcio Junior](https://www.linkedin.com/in/marciojuniorr/)
- **GitHub PentestWrite**: [Repositório de Cibersegurança](https://github.com/JuniorSixx/PentestWrite)
- **Portfólio**: [Site Pessoal](https://port-folio-blush-nine.vercel.app/)

## 📚 Projetos Relacionados

Este projeto faz parte de uma série de estudos em cibersegurança. Confira outros projetos no repositório [PentestWrite](https://github.com/JuniorSixx/PentestWrite):

- Scanner de Portas TCP
- Ferramentas de Pentest
- Writeups de TryHackMe
- Labs de Cibersegurança

## ⚖️ Responsabilidade

O desenvolvedor não se responsabiliza pelo uso inadequado desta ferramenta. Use apenas em ambientes controlados e para fins educacionais.

## 📄 Licença

Este projeto é destinado exclusivamente para fins educacionais e de pesquisa em cibersegurança.

---

**🌌 "No mundo digital, a corrupção é apenas uma questão de perspectiva..."**
