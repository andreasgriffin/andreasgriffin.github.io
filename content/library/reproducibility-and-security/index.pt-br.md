---
title: Seguranca e reprodutibilidade
description: 'O Bitcoin-Safe segue padroes elevados de seguranca binaria: builds reproduziveis, commits assinados, releases assinadas e monitorizacao externa independente.'
draft: false
bucket: features
tags:
- Featured
- Security
images:
- logo.png
keywords:
- reproducible builds
- verify binaries
- signed commits
- signed releases
- appimage
- flatpak
- windows exe
- binary security
weight: 18
---

### {{< page-title >}}
{{< page-description >}}
<br>

![Resultados de builds reproduziveis para Bitcoin-Safe](logo.png)
{ .img-fluid .mb-5 .float-end style="max-width: 500px;" }

Implementamos varias camadas de protecao para a integridade dos downloads no site, para que a aplicacao que descarrega corresponda realmente ao codigo-fonte publico:

- **Builds reproduziveis**: Os builds Linux (`deb`, `AppImage`, `Flatpak`) são reproduzíveis. Nos executáveis Windows (`portable exe` e `setup exe`), a assinatura do arquivo distribuído é removida antes da comparação. Esta afirmação não inclui macOS.
- **Historico assinado do repositorio**: O [repositorio GitHub do Bitcoin-Safe](https://github.com/andreasgriffin/bitcoin-safe/commits/main) publica commits assinados e verificados, para que os revisores possam confirmar quem criou o codigo que entrou numa release.
- **Binarios assinados**: Os arquivos de release sao assinados com a [chave publica PGP]({{< gpg_key_link >}}) do Bitcoin-Safe, e os binarios Windows seguem tambem a [politica de assinatura de codigo]({{< ref-fallback "download#download-windows" >}}).
- **Verificacoes independentes de reprodutibilidade**: [WalletScrutiny](https://walletscrutiny.com/desktop/bitcoin.safe/) lista builds do Bitcoin-Safe reproduzidos de forma independente. Os relatórios identificam os arquivos, as plataformas e os métodos de comparação; uma verificação de build não é uma auditoria de segurança.
- **Monitorizacao continua de assinaturas**: [BinaryWatch](https://binarywatch.org/) verifica regularmente os arquivos de release do Bitcoin-Safe e se as respetivas assinaturas continuam validas face a [chave publica PGP]({{< gpg_key_link >}}) do Bitcoin-Safe.
- **Verificacao de atualizacoes**: As atualizacoes sao mostradas no Bitcoin-Safe e a respetiva assinatura e verificada automaticamente.
- **Proteção contra servidores maliciosos**: Um servidor malicioso pode enviar à carteira uma transação não confirmada, inválida e conflitante, induzindo o usuário a aumentar sua taxa e pagar ao atacante. Essa classe de ataque foi divulgada em [GHSA-6jp4-8v48-cc5v](https://github.com/advisories/GHSA-6jp4-8v48-cc5v). O Bitcoin-Safe verifica as assinaturas das entradas da própria carteira em transações sincronizadas e criadas localmente, rejeitando as inválidas ([PR #873](https://github.com/andreasgriffin/bitcoin-safe/pull/873)). As assinaturas Taproot ANYONECANPAY e SINGLE ainda não são cobertas.


Em conjunto, estas medidas colocam o Bitcoin-Safe num pequeno grupo de projetos que tratam a seguranca dos binarios como uma parte central da seguranca do usuário, e nao como um detalhe adicionado mais tarde.

### A seguranca e a consideracao principal em todos os aspetos do Bitcoin-Safe

Para alem da integridade binaria, o Bitcoin-Safe foi concebido com predefinicoes seguras, boas praticas operacionais e orientacao clara para o usuário. Alguns exemplos:

- **Custodia centrada em hardware**: O Bitcoin-Safe exige [assinantes de hardware]({{< ref-fallback "library/supported-hardware-signers" >}}), para que as seeds permaneçam em dispositivos dedicados em vez de se tornarem segredos expostos num computador de uso geral.
- **Fluxo de configuracao mais seguro**: O assistente de configuracao ajuda a criar wallets realmente prontas para uso real, incluindo testes de [assinantes de hardware]({{< ref-fallback "library/supported-hardware-signers" >}}), [folhas PDF de backup]({{< ref-fallback "library/pdf-export/" >}}) e orientacoes sobre como guardar os assinantes de hardware e os backups de seed.
- **Verificacao de enderecos de rececao**: O Bitcoin-Safe facilita [verificar enderecos de rececao]({{< ref-fallback "library/verify-receive-address/" >}}) no proprio assinante antes de os partilhar.
- **Detecao de envenenamento de enderecos**: Avisa sobre [enderecos suspeitos e parecidos]({{< ref-fallback "library/address-poisoning/" >}}).
- **Seguranca multisig**: O Bitcoin-Safe suporta wallets multisig, para que valores maiores possam ser protegidos por varios dispositivos ou pessoas em vez de um unico ponto de falha.
- **Colaboracao que torna a multisig mais facil**: O Bitcoin-Safe torna a [colaboracao multisig]({{< ref-fallback "library/collaboration/" >}}) pratica, tornando muito mais facil coordenar a configuracao e a assinatura no mundo real.
- **Fluxos de assinatura claros**: Ecras de assinatura especificos por dispositivo reduzem a confusao durante a revisao de PSBTs e ajudam os usuários a tomar a acao correta no assinante correto.
