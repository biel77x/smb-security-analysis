# Triagem defensiva de autenticações SMB

**Estudo complementar ao desafio da DIO • Gabriel Martins Barros**

Qual alerta merece atenção primeiro? A origem P2 registrou três falhas e, em seguida, uma autenticação bem-sucedida para a mesma conta. A origem P4 também teve três falhas. A diferença entre os casos orienta a ordem da investigação.

Este laboratório usa 13 eventos fictícios de um único dia. O CSV representa autenticações já normalizadas. Não contém senhas, dados da academia ou capturas de servidores. O programa roda localmente sem conexão de rede. A prática com Kali Linux, Metasploitable 2, Medusa e smbclient solicitada no desafio não foi executada nem comprovada por este material.

## Reproduzir no Windows

Extraia a pasta, abra o terminal nela e execute com Python 3.9 ou posterior. Em Linux, use python3 no lugar de py.

```sh
py analisar.py
py -m unittest -v
```

[Entrada](eventos.csv) → [Analisador](analisar.py) → [Alertas gerados](alertas.csv) · [Testes](test_analise.py)

## Relatório da amostra

| Eventos | Observação | Decisão de triagem |
|---|---|---|
| 03–06 · P2 | Duas sinalizações para a mesma sequência | Revisar primeiro. Confirmar com o titular e correlacionar a sessão com a auditoria de acesso aos arquivos. |
| 07–09 · P3 | Três contas distintas na mesma origem | Verificar se a estação é compartilhada. Os registros não revelam se houve reutilização de uma senha. |
| 10–12 · P4 | Três falhas sem sucesso posterior na amostra | Conferir se existe uma tarefa agendada com credencial desatualizada. Essa hipótese precisa de confirmação. |
| 01–02 e 13 | Uma falha seguida de sucesso e um sucesso isolado | Nenhuma regra disparou. Isso não atesta que os acessos eram legítimos. |

**Resultado** — Quatro alertas em três origens. Os dois alertas de P2 compartilham evidências. Contá-los como duas invasões seria um erro.

## Critérios e limites

A janela móvel inclui os cinco minutos anteriores. O programa sinaliza a terceira falha da mesma conta por origem e a terceira conta distinta com falha por origem. Um sucesso após pelo menos três falhas gera um alerta adicional e encerra a sequência daquela conta na origem. Os limites foram escolhidos para o exercício. O arquivo contém apenas um dia e usa a ordem das linhas para desempatar horários iguais.

A amostra não tem rótulos de comprometimento. Não é possível calcular a taxa de falsos positivos ou comprovar leitura de arquivos. Para avaliar os alertas, registre a confirmação do responsável, o contexto da estação e a evidência independente antes de classificar o caso. Em aplicações web, diferencie falhas de senha, etapas adicionais de MFA e erros de sessão pelos registros do servidor.

## Prevenção

Avaliar limitação de tentativas e MFA nos fluxos compatíveis. Revisar permissões de compartilhamento e monitorar o uso efetivo das sessões. No exemplo do Windows, o evento 5145 registra uma verificação de acesso ao compartilhamento. Ele não é a fonte deste CSV.

## Leituras

- [OWASP — Authentication Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Authentication_Cheat_Sheet.html)
- [Microsoft Learn — Auditoria de compartilhamentos, evento 5145](https://learn.microsoft.com/en-us/previous-versions/windows/it-pro/windows-10/security/threat-protection/auditing/event-5145)
