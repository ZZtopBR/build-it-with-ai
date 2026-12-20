# DIY 07: Servidor do Google para o seu app, sem susto na fatura

> TrustForge, 18/12/2026. Acompanha o vídeo "Seu app no ar, sem susto na fatura".

## O que você vai montar
Um projeto no Firebase, o servidor pronto do Google, em quatro passos:

| Passo | O quê | Para quê |
|---|---|---|
| 1 | Projeto no plano Spark | começar sem custo e sem cartão |
| 2 | Login (Authentication) e banco de dados (Cloud Firestore) | o app tem usuários e guarda dados sem servidor próprio |
| 3 | Regras de acesso | cada usuário vê só o que é dele |
| 4 | Teto de gasto combinado e corte automático | antes de passar para o plano pago |

É o mesmo serviço que roda por trás do EduApp, o app de estudo que a TrustForge construiu.

## Quem usa isso no mercado
- Pequenas empresas que querem app ou site com login sem manter servidor.
- Consultorias e freelancers que entregam app para cliente e precisam dar um custo previsível.
- Times que querem validar uma ideia antes de investir em infraestrutura.

## Por que funciona
- Login, banco de dados, arquivos e hospedagem prontos, num console só.
- No plano Spark não há cartão: quando a cota grátis acaba, o serviço para até a cota renovar. Não chega fatura.
- No plano pago (Blaze), o alerta de orçamento **só avisa, não trava a conta**. O corte é montado à parte (passo 4).

## O que entra sem custo (conferido em 18/12/2026; peça à sua IA para conferir de novo em firebase.google.com/pricing)
- **Cloud Firestore:** 50 mil leituras, 20 mil gravações e 20 mil exclusões por dia; 1 GB guardado.
- **Authentication:** login por e-mail e senha e por conta Google. Login por SMS cobra por mensagem e pede o plano pago.
- **Cloud Storage (arquivos):** desde fevereiro de 2026 pede o plano Blaze. O Blaze mantém uma faixa de uso sem custo.
- **Cloud Functions (código rodando no servidor):** só no Blaze.

## O que você precisa ter
- Uma conta Google.
- Windows 10 ou 11 com Node.js (versão LTS) para a ferramenta de linha de comando do Firebase.
- Para o passo 4: uma conta de faturamento do Google Cloud, de quem paga a conta. O cartão é digitado por essa pessoa, nunca pela IA.
- Um assistente de IA que roda comandos no seu PC (Claude Code, um agente de código ou similar) ou paciência para colar os comandos.

## Como funciona
```
app (celular ou site) ──► Authentication (quem é o usuário)
                     └──► Cloud Firestore (os dados) ◄── regras (quem lê e grava o quê)
plano Blaze: orçamento ──► Pub/Sub ──► função de corte ──► desliga o faturamento no teto
```

## Passo a passo

### Passo 0: ferramentas
1. `winget install -e --id OpenJS.NodeJS.LTS`
2. Feche e abra o terminal. `node -v` tem de responder.
3. `npm install -g firebase-tools`
4. `firebase login`: abre o navegador. O login é você quem faz.

### Passo 1: projeto no plano sem custo
1. Abra console.firebase.google.com e clique em **Criar projeto**. O Google Analytics é opcional.
2. Confira no menu da esquerda, embaixo: o plano tem de ser **Spark**. Não adicione cartão agora.
3. Na pasta do app: `firebase init` e escolha **Firestore** (e **Hosting**, se tiver site). Aponte para o projeto que você criou.

### Passo 2: login e banco de dados
1. **Authentication → Começar.** Ative **E-mail/senha** e **Google**.
2. **Firestore Database → Criar banco de dados.** Escolha o local perto dos usuários (no Brasil, `southamerica-east1`, São Paulo). **O local não muda depois.**
3. Comece no **modo de produção** (tudo fechado). As regras do passo 3 abrem só o necessário.
4. Ligue o app ao projeto: no console, **Adicionar app** (Android, iOS ou Web). Em Flutter: `dart pub global activate flutterfire_cli` e depois `flutterfire configure`.

### Passo 3: regras de acesso
1. Arquivo `firestore.rules` (modelo no fim deste guia): cada usuário lê e grava só o documento com o próprio identificador.
2. Teste antes de publicar: `firebase emulators:start` roda o banco no seu PC, ou use o **Playground de regras** no console.
3. Publique: `firebase deploy --only firestore:rules`.
4. Teste com dois usuários: a Ana abre os dados da Ana; o Bruno, tentando abrir os dados da Ana, tem de receber "permission denied".

### Passo 4: teto de gasto (antes de ir para o plano pago)
O Spark basta para começar. Vai precisar do Blaze quem quer arquivos (Storage), código no servidor (Functions) ou mais uso do que a cota. Antes de trocar:
1. **Combine por escrito com quem paga:** o valor do mês e o que acontece quando ele chega (o app para até alguém aumentar o teto).
2. **Orçamento:** console do Google Cloud → **Faturamento → Orçamentos e alertas → Criar orçamento**, só para este projeto, com o valor combinado e alertas em 50%, 90% e 100%. Isso avisa; não trava.
3. **Corte automático:** siga o guia oficial do Google **"Disable billing usage with notifications"** (docs.cloud.google.com/billing/docs/how-to/disable-billing-with-notifications). O orçamento manda o aviso para um tópico do Pub/Sub; uma função lê o aviso e, quando o gasto passa do teto, tira o faturamento do projeto.
4. **Antes de ligar de verdade, leia os avisos do próprio Google:**
   - o aviso de custo chega com atraso, então o gasto pode passar um pouco do teto antes do corte;
   - sem faturamento, **todos** os serviços do projeto param, inclusive os grátis;
   - recursos podem ser apagados sem volta.
5. O exemplo em Python do Google começa em modo simulado (`SIMULATE_DEACTIVATION = True`): só registra no log. Teste assim num projeto de teste, confira o log e só então mude para `False`.

## Onde dá errado
1. **Banco aberto "para testar".** O modo de teste deixa qualquer pessoa ler e gravar por 30 dias. Comece fechado e abra pelas regras.
2. **Local errado do banco.** Não muda depois; escolher longe dos usuários deixa o app mais lento.
3. **Achar que o alerta de orçamento trava a conta.** Ele só manda e-mail. Quem trava é o corte do passo 4.
4. **Leitura em excesso.** Uma tela que relê a lista inteira a cada toque gasta a cota de 50 mil leituras rápido. Leia só o que a tela mostra e use paginação.
5. **Chave no código público.** A configuração do app identifica o projeto; quem protege os dados são as regras. Senha, conta de serviço e chave privada nunca vão para o GitHub.
6. **Cartão sem combinado.** Passar para o Blaze sem teto e sem conversa com quem paga é o caminho da fatura-surpresa.

## Para a IA que vai te guiar
Copie o bloco abaixo para o seu assistente de IA, junto com este arquivo.

```
Você vai me ajudar a montar o servidor do meu app no Firebase, seguindo este guia (DIY 07).
Regras:
1. Um passo por vez, na ordem do guia. Depois de cada passo, me mostre o resultado antes de seguir.
2. Os nomes de tela e os comandos mudam. Antes de cada passo, confira a documentação oficial do Firebase e me avise se mudou.
3. Login, cartão e qualquer botão de autorizar são meus. Nunca me peça senha, token ou chave no chat.
4. O banco começa fechado (modo de produção). Regras só abrem o necessário, e você testa no emulador antes de publicar.
5. Não troque o plano para Blaze. Se algum recurso pedir o Blaze, pare e me explique o porquê e o custo.
6. No passo 4, deixe o corte em modo simulado e me mostre o log antes de qualquer mudança real.
7. Se der erro, pare, me mostre a mensagem e explique em palavras simples antes de tentar outra coisa.
```

## Modelo para copiar

**firestore.rules**
```
rules_version = '2';
service cloud.firestore {
  match /databases/{database}/documents {
    match /usuarios/{uid} {
      allow read, write: if request.auth != null && request.auth.uid == uid;
    }
  }
}
```

**Comandos**
```
npm install -g firebase-tools
firebase login
firebase init
firebase emulators:start
firebase deploy --only firestore:rules
```

**Combinado de teto (para mandar a quem paga)**
```
Projeto: ______   Teto por mês: R$ ______ (ou US$ ______)
Alertas em 50%, 90% e 100% para: ______
Ao chegar no teto: o faturamento do projeto é desligado e o app para até alguém aumentar o teto.
Quem pode aumentar o teto: ______
```

Fontes: firebase.google.com/pricing · Perguntas frequentes do Cloud Storage para Firebase (mudanças anunciadas em setembro de 2024) · docs.cloud.google.com/billing/docs/how-to/disable-billing-with-notifications.

---
TrustForge Solutions · https://t-forge.net
