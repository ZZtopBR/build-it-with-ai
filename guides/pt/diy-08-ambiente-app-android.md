# DIY 08: O ambiente para entregar app Android, no seu PC

> TrustForge, 18/12/2026. Acompanha o vídeo "O ambiente para entregar app Android".

## O que você vai montar
Quatro peças no seu Windows, que juntas fazem, testam e entregam um app Android:

| Peça | Ferramenta | O que faz |
|---|---|---|
| 1 | Git | guarda cada versão do projeto e mostra quem mudou o quê |
| 2 | Android Studio | traz o kit do Android (SDK) e um celular virtual (emulador) para testar |
| 3 | Flutter | faz o app; o mesmo código serve depois para iPhone |
| 4 | Uma IA que roda comandos no PC | escreve e testa o código com você |

No fim, o comando `flutter doctor` confere tudo, item por item. É com esse ambiente que a TrustForge construiu o EduApp, o app de estudo dela.

## Quem usa isso no mercado
- Consultorias e freelancers que entregam app para cliente.
- Pequenas empresas que querem um app próprio sem montar um time inteiro.
- Times que precisam de Android e iPhone com um código só.

## Por que funciona
- Uma máquina que compila de primeira tira semanas de atraso do começo do projeto.
- Git, Android Studio e Flutter são grátis.
- Com o Git, cada mudança da IA fica registrada: você revisa, aprova ou volta atrás.

## O que você precisa ter (conferido em 18/12/2026)
- **Windows 10 ou 11 de 64 bits.**
- **16 GB de memória RAM.** É o que o Google indica para o emulador rodar bem.
- **Uns 30 GB livres no disco:** Android Studio, kit do Android, a imagem do celular virtual, o Flutter e os seus projetos.
- Virtualização ligada no PC (o emulador precisa). O passo 2 mostra como conferir.
- Para iPhone: o app só compila num **Mac** com Xcode. No Windows você faz e testa a versão Android.
- Um assistente de IA que roda comandos no seu PC (Claude Code, um agente de código ou similar).

## Como funciona
```
você + IA ──► código Flutter ──► Git (cada versão guardada)
                     │
                     └──► flutter run ──► Android Studio (kit + celular virtual) ──► app no emulador ou no seu celular
flutter doctor confere: Flutter, Windows, Android toolchain, Android Studio, aparelho conectado
```

## Passo a passo

### Passo 1: Git
1. `winget install -e --id Git.Git`
2. Feche e abra o terminal. `git --version` tem de responder.
3. Diga ao Git quem é você (aparece em cada versão):
   `git config --global user.name "Seu Nome"` e `git config --global user.email "seu@email"`

### Passo 2: Android Studio
1. `winget install -e --id Google.AndroidStudio` (ou baixe em developer.android.com/studio).
2. Abra e siga o assistente com a instalação padrão.
3. Tela inicial → **More Actions → SDK Manager.**
   - Aba **SDK Platforms:** marque a primeira linha com **API Level 36** (ou a mais nova que o guia do Flutter pedir).
   - Aba **SDK Tools:** marque **Android SDK Build-Tools**, **Android SDK Command-line Tools**, **Android Emulator**, **Android SDK Platform-Tools**, **CMake** e **NDK (Side by side)**. Clique em **Apply**.
4. Virtualização: no Gerenciador de Tarefas → Desempenho → CPU, "Virtualização" tem de dizer **Habilitado**. Se disser desabilitado, ela se liga na BIOS do PC (procure "VT-x", "AMD-V" ou "SVM"). Depois, em "Ativar ou desativar recursos do Windows", marque **Plataforma do Hipervisor do Windows** e reinicie.
5. Celular virtual: **More Actions → Virtual Device Manager → +**. Escolha um telefone, baixe uma imagem do Android e, em **Additional settings → Emulated Performance**, escolha a aceleração gráfica com **Hardware**. Clique no ▶ e espere o celular abrir.

### Passo 3: Flutter
1. Caminho mais rápido: instale o VS Code e a extensão **Flutter**; ela baixa o Flutter e acerta o PATH (o guia oficial chama isso de "Install Flutter with VS Code").
2. Caminho manual: baixe o Flutter estável mais novo (zip para Windows) da página oficial, extraia em `%USERPROFILE%\develop` (pasta sem espaço nem acento) e coloque `%USERPROFILE%\develop\flutter\bin` no topo do PATH.
3. Feche e abra o terminal. `flutter --version` tem de responder.
4. Aceite as licenças do Android: `flutter doctor --android-licenses` (leia e responda `y`).

### Passo 4: a IA no terminal
1. Instale o assistente de IA que você usa, seguindo a página oficial dele.
2. Abra o terminal na pasta do projeto e peça uma coisa pequena: "crie a tela de cadastro e rode os testes".
3. Regra de ouro: a IA trabalha num ramo do Git; você lê o que mudou (`git diff`) e só então aprova.

### Passo 5: conferir tudo
1. `flutter doctor`. O que tem de aparecer com visto: **Flutter**, **Windows Version**, **Android toolchain**, **Android Studio** e **Connected device**. Itens de outras plataformas (Chrome, Visual Studio) só importam se você for fazer site ou app de Windows.
2. `flutter emulators` e `flutter devices`: pelo menos um aparelho marcado como **android**.
3. Primeiro app:
   ```
   flutter create meu_app
   cd meu_app
   git init
   git add .
   git commit -m "primeira versão"
   flutter run
   ```
   O app de exemplo abre no celular virtual.

## Onde dá errado
1. **Instalar o plugin do Flutter no Android Studio e achar que basta.** Sem o Flutter no PATH, o comando `flutter` não existe.
2. **Pasta com espaço ou acento** (ex.: `C:\Meus Programas`). O Flutter e o Gradle tropeçam. Use `%USERPROFILE%\develop`.
3. **Licenças não aceitas.** O `flutter doctor` reclama do Android toolchain até rodar `flutter doctor --android-licenses`.
4. **Emulador que não abre ou trava.** Quase sempre é virtualização desligada ou pouca memória. Feche programas pesados.
5. **Antivírus apagando o `flutter.bat`.** Se a pasta `bin` estiver sem ele, restaure da quarentena.
6. **IA mexendo sem registro.** Sem Git, uma mudança ruim da IA não tem volta. Faça commit antes de cada pedido.
7. **Esperar compilar iPhone no Windows.** Não compila. O código é o mesmo; a compilação para iPhone é num Mac.

## Para a IA que vai te guiar
Copie o bloco abaixo para o seu assistente de IA, junto com este arquivo.

```
Você vai me ajudar a montar, no meu Windows, o ambiente para fazer app Android deste guia (DIY 08): Git, Android Studio, Flutter e você.
Regras:
1. Antes de tudo, confira o meu PC: versão do Windows (64 bits?), memória RAM, espaço livre no disco e se a virtualização está habilitada. Me mostre e pare se faltar algo.
2. Um passo por vez, na ordem do guia. Depois de cada passo, rode o teste do passo e me mostre o resultado antes de seguir.
3. Os comandos e as versões mudam. Antes de cada instalação, confira a página oficial (docs.flutter.dev e developer.android.com) e me avise se mudou.
4. Mudança de BIOS, login e licença são comigo: me explique e espere eu fazer.
5. Nunca me peça senha, token ou chave no chat.
6. Se der erro, pare, me mostre a mensagem e explique em palavras simples antes de tentar outra coisa.
7. No fim, rode flutter doctor e me mostre a saída inteira, e abra o app de exemplo no celular virtual.
```

## Modelo para copiar

**Instalação**
```
winget install -e --id Git.Git
winget install -e --id Google.AndroidStudio
git config --global user.name "Seu Nome"
git config --global user.email "seu@email"
flutter doctor --android-licenses
flutter doctor
flutter emulators
flutter devices
```

**Rotina com a IA**
```
git checkout -b tela-cadastro
(pedido à IA: "crie a tela de cadastro e rode os testes")
git diff
flutter test
git add .
git commit -m "tela de cadastro"
```

Fontes: docs.flutter.dev (Install Flutter; Set up Android development) · developer.android.com/studio (requisitos e aceleração do emulador).

---
TrustForge Solutions · https://t-forge.net
