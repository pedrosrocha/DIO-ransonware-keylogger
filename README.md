# Projeto de Conclusão: Estudos de Malware (Ransomware e Keylogger)

Este projeto foi desenvolvido como parte da conclusão do curso "Introdução à Cibersegurança" da DIO. O objetivo é demonstrar de forma prática os conceitos aprendidos sobre malwares, especificamente através da criação de um ransomware e um keylogger simulados para fins estritamente educacionais.

**Aviso:** Este projeto é para fins educacionais. A utilização indevida destes scripts é de inteira responsabilidade do usuário.

---

## 🇧🇷 Versão em Português

### Visão Geral do Projeto

O projeto consiste em dois scripts principais que simulam o comportamento de malwares comuns:

1.  **Ransomware (`ransonware.py`):** Um script que criptografa arquivos em um diretório específico.
2.  **Keylogger (`keylogger_email.py`):** Um script que captura as teclas digitadas e as envia por e-mail.

### Como Funciona

#### Ransomware

-   **`ransonware.py`**:
    1.  Gera uma chave de criptografia única.
    2.  Envia esta chave para um e-mail pré-definido, simulando a exfiltração da chave pelo atacante.
    3.  Busca por arquivos no diretório `test_files/`.
    4.  Criptografa cada arquivo encontrado.
    5.  Cria uma "nota de resgate" (`LEIA ISSO.txt`) instruindo a vítima a entrar em contato.

-   **`descriptografar.py`**:
    1.  Utiliza uma chave (que deve ser inserida manualmente no script) para descriptografar os arquivos.
    2.  Percorre o diretório `test_files/` e reverte o processo de criptografia, restaurando os arquivos.

#### Keylogger

-   **`keylogger_email.py`**:
    1.  Registra todas as teclas pressionadas pelo usuário.
    2.  Armazena os logs em uma variável.
    3.  A cada 60 segundos, envia os logs acumulados para um e-mail pré-definido.
    4.  As credenciais de e-mail são carregadas a partir de um arquivo `.env` para maior segurança.

### Medidas de Prevenção e Defesa

Com base no estudo destes malwares, algumas medidas de defesa são essenciais:

1.  **Antivírus e Anti-malware:** Manter um software de segurança atualizado é a primeira linha de defesa, capaz de detectar e bloquear scripts maliciosos com base em assinaturas e comportamento.
2.  **Firewall:** Um firewall bem configurado pode impedir que malwares (como o ransomware e o keylogger) se comuniquem com o servidor do atacante para enviar dados (chaves de criptografia, logs de teclas).
3.  **Sandboxing:** Executar arquivos suspeitos em um ambiente isolado (sandbox) permite analisar seu comportamento sem arriscar a integridade do sistema principal.
4.  **Conscientização do Usuário:** A maioria das infecções ocorre por ação do usuário (phishing, download de arquivos de fontes não confiáveis). Educar os usuários a reconhecer ameaças é fundamental.
5.  **Backups Regulares:** Manter backups atualizados e desconectados da rede é a forma mais eficaz de se recuperar de um ataque de ransomware sem pagar o resgate.
6.  **Mínimo Privilégio:** Executar tarefas com contas de usuário que tenham apenas as permissões necessárias limita o dano que um malware pode causar.

---

## 🇬🇧 English Version

### Project Overview

This project was developed as a final requirement for the "Introduction to Cybersecurity" course from DIO. The goal is to practically demonstrate the concepts learned about malware, specifically by creating a simulated ransomware and a keylogger for strictly educational purposes.

**Disclaimer:** This project is for educational purposes only. The user is solely responsible for any misuse of these scripts.

### How It Works

#### Ransomware

-   **`ransonware.py`**:
    1.  Generates a unique encryption key.
    2.  Sends this key to a predefined email, simulating the attacker's exfiltration of the key.
    3.  Searches for files in the `test_files/` directory.
    4.  Encrypts each file found.
    5.  Creates a "ransom note" (`LEIA ISSO.txt`) instructing the victim to make contact.

-   **`descriptografar.py`**:
    1.  Uses a key (which must be manually inserted into the script) to decrypt the files.
    2.  It traverses the `test_files/` directory and reverses the encryption process, restoring the files.

#### Keylogger

-   **`keylogger_email.py`**:
    1.  Records all keystrokes pressed by the user.
    2.  Stores the logs in a variable.
    3.  Every 60 seconds, it sends the accumulated logs to a predefined email address.
    4.  Email credentials are loaded from a `.env` file for better security.

### Prevention and Defense Measures

Based on the study of these malwares, several defense measures are essential:

1.  **Antivirus and Anti-malware:** Keeping security software updated is the first line of defense, capable of detecting and blocking malicious scripts based on signatures and behavior.
2.  **Firewall:** A well-configured firewall can prevent malware (like the ransomware and keylogger) from communicating with the attacker's server to send data (encryption keys, key logs).
3.  **Sandboxing:** Running suspicious files in an isolated environment (sandbox) allows for the analysis of their behavior without risking the integrity of the main system.
4.  **User Awareness:** Most infections occur due to user actions (phishing, downloading files from untrusted sources). Educating users to recognize threats is crucial.
5.  **Regular Backups:** Maintaining up-to-date backups that are disconnected from the network is the most effective way to recover from a ransomware attack without paying the ransom.
6.  **Least Privilege:** Performing tasks with user accounts that have only the necessary permissions limits the damage a malware can cause.
