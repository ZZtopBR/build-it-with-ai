# DIY 06: Um estúdio de vídeo grátis no seu PC

> TrustForge, 18/12/2026. Acompanha o vídeo "5 ferramentas grátis que fazem estes vídeos".

## O que você vai montar
Cinco ferramentas grátis e de código aberto, instaladas no seu Windows, que juntas fazem um vídeo curto animado e narrado:

| Estação | Ferramenta | O que faz |
|---|---|---|
| 1 | Stable Diffusion XL 1.0 | desenha as imagens (fundos, capas, personagens) |
| 2 | WanGP (com o modelo Wan 2.2) | coloca a imagem em movimento |
| 3 | Chatterbox, pacote português do Brasil | fala o seu texto com uma voz clonada |
| 4 | Whisper | escuta cada frase e confere se saiu certa |
| 5 | FFmpeg | junta imagem, voz e música no tamanho de cada rede |

É a mesma linha de montagem que faz os vídeos da TrustForge.

## Quem usa isso no mercado
- Pequenas empresas e profissionais liberais que querem vídeo próprio para Reels, TikTok e Shorts sem pagar estúdio.
- Agências e social medias que precisam de muitas peças por semana.
- Criadores de conteúdo que não querem aparecer nem gravar a própria voz toda vez.

## Por que funciona
- Tudo roda no seu PC: o texto, a imagem e a voz não saem da sua máquina.
- Não tem mensalidade de ferramenta. O custo é o PC, a luz e o seu tempo.
- Cada estação conversa com a outra por arquivo (png, mp4, wav), então dá para automatizar com um script e uma IA.

## O que você precisa ter
- Windows 10 ou 11.
- Placa de vídeo **NVIDIA** com pelo menos **6 GB** de memória (a nossa é uma RTX 4050 de notebook, 6 GB). Sem NVIDIA, as estações 1 a 3 ficam lentas demais.
- **16 GB** de memória RAM. Com isso dá, mas **uma ferramenta pesada por vez**.
- Cerca de **50 GB** livres no disco (os modelos do WanGP ocupam ~13 GB; o SDXL, ~7 GB; o Chatterbox, alguns GB; o Whisper small, ~0,5 GB; mais os ambientes do Python).
- Python 3.11, Git e uma conexão boa para baixar os modelos na primeira vez.
- Um assistente de IA que roda comandos no seu PC (Claude Code, um agente de código ou similar) ou paciência para colar os comandos.

Licenças (conferidas em 18/12/2026; peça à sua IA para conferir de novo na página oficial):
- **SDXL 1.0:** CreativeML Open RAIL++-M. Grátis, uso comercial permitido, com uma lista de usos proibidos (Anexo A da licença).
- **WanGP:** WanGP Community License 2.0. Grátis, inclusive dentro de empresa. Pede crédito ao WanGP só quando você vende ou licencia diretamente um vídeo feito com ele. Não pode revender o próprio WanGP. O modelo Wan tem licença própria.
- **Chatterbox:** MIT. Todo áudio sai com uma marca d'água inaudível (Perth).
- **Whisper:** MIT.
- **FFmpeg:** LGPL/GPL. Usar é livre; as obrigações aparecem só se você redistribuir o programa.

## Como funciona
```
texto da cena ──► SDXL ──► imagem.png ──► WanGP ──► cena.mp4 ─┐
roteiro ───────► Chatterbox ──► voz.wav ──► Whisper (confere) ─┼──► FFmpeg ──► final.mp4
música (sua ou de licença livre) ──────────────────────────────┘
```

## Passo a passo
Cada ferramenta mora na sua própria pasta, com o seu próprio ambiente do Python. Misturar as cinco num ambiente só quebra versões.

### Passo 0: conferir o PC
1. `nvidia-smi` mostra a placa e a memória livre. Se não abrir, instale o driver da NVIDIA antes de tudo.
2. Instale o básico: `winget install -e --id Python.Python.3.11`, `winget install -e --id Git.Git`.
3. Feche programas que usam a placa de vídeo (jogos, modelos de linguagem locais como o Ollama).

### Passo 1: FFmpeg
1. `winget install -e --id Gyan.FFmpeg`
2. Feche e abra o terminal. `ffmpeg -version` tem de responder.

### Passo 2: Whisper
1. Pasta `C:\estudio\whisper`, ambiente: `py -3.11 -m venv .venv`, depois `.venv\Scripts\activate`.
2. `pip install -U openai-whisper`
3. Teste: `whisper teste.wav --model small --language pt`. Ele escreve o que ouviu, com pontuação.

### Passo 3: Chatterbox em português do Brasil
1. Pasta `C:\estudio\voz`, ambiente novo como no passo 2.
2. Instale o PyTorch com placa de vídeo pelo comando que a página oficial mostra hoje (pytorch.org, "Get Started": Windows, Pip, Python, CUDA).
3. `pip install chatterbox-tts`. Confira depois: `python -c "import torch; print(torch.cuda.is_available())"` tem de dizer `True`. Se disser `False`, o pip trocou o PyTorch por um sem placa: reinstale o do item 2.
4. Grave a voz de referência: 10 a 20 segundos, sala silenciosa, falando natural. Pode ser a sua voz ou a de quem autorizou por escrito.
5. O modelo multilíngue geral com `language_id="pt"` fala com sotaque de Portugal. Para o Brasil, use o pacote oficial `ResembleAI/Chatterbox-Multilingual-pt-br` (MIT). O carregador que usamos está no "Modelo para copiar".
6. Teste com uma frase curta e ouça antes de seguir.

### Passo 4: Stable Diffusion XL
1. Pasta `C:\estudio\imagem`, ambiente novo, PyTorch com placa (como no passo 3).
2. `pip install diffusers transformers accelerate safetensors`
3. Use o modelo `stabilityai/stable-diffusion-xl-base-1.0` em fp16 e o VAE `madebyollin/sdxl-vae-fp16-fix`.
4. Com 6 GB, ligue `pipe.enable_sequential_cpu_offload()` (mais lento, cabe). Com 8 GB ou mais, `pipe.enable_model_cpu_offload()`.
5. Na nossa placa de 6 GB: ~60 s para carregar e ~75 s por imagem.

### Passo 5: WanGP
1. `git clone https://github.com/deepbeepmeep/Wan2GP.git C:\estudio\wan2gp`
2. Dê dois cliques em `scripts\install.bat` e escolha **Autoselect** (ele escolhe as peças para a sua placa). Há também o WanGP Manager, um app experimental para Windows que faz a instalação guiada.
3. Para abrir: `scripts\run.bat`. A tela abre no navegador.
4. Numa placa de 6 GB, use o Wan 2.2 de 5B. Em pé, 704x1280 com 81 quadros funcionou aqui; 121 quadros estourou a memória.
5. Se faltar memória de vídeo: `scripts\gpumem.cmd` mostra quem está usando a placa.

### Passo 6: um teste de ponta a ponta
1. SDXL: uma imagem em pé.
2. WanGP: a mesma imagem vira uma cena de 81 quadros.
3. Chatterbox: uma frase de 5 segundos.
4. Whisper: confira se ouviu a frase certa, com o ponto final certo.
5. FFmpeg: junte cena e voz no padrão do "Modelo para copiar" e assista no celular.

## Onde dá errado (os nossos erros)
1. **Duas ferramentas pesadas juntas.** Com 16 GB, o WanGP morreu no fim de uma cena, sem mensagem de erro, porque a voz estava sendo gerada ao mesmo tempo. Uma por vez.
2. **Modelo de linguagem local aberto na mesma placa** (Ollama): derrubou o SDXL e deixou a voz 5 vezes mais lenta. Olhe o `nvidia-smi` antes de começar.
3. **Sotaque de Portugal.** O modelo geral em "pt" não é o do Brasil: use o pacote pt-BR.
4. **Palavra estrangeira e sigla.** O modelo do Brasil leu "Claude" como "Cláudio" e "TrustForge" com letras do português. Escreva para a voz como se fala ("Clód", "Trâst Fórge", "Édu-Áp", "uátsap"; siglas soletradas) e deixe a grafia certa só na tela. Gere várias tomadas e fique com a que o Whisper escreve certo: a mesma troca pode grudar na palavra de antes ("a Trâst" virou "atrás de") e soar como outra coisa, até palavrão.
5. **Pergunta seguida de afirmação.** A subida da pergunta passou para a frase seguinte, e "Fala com a gente." saiu como pergunta. Gere as duas frases separadas e junte; o Whisper confirma pelo ponto que ele escreve.
6. **Pausa longa parece travada.** Silêncio acima de ~0,35 s entre frases soa estranho. Corte para 0,2 a 0,35 s.
7. **Descrição longa no SDXL.** Ele lê só ~77 pedaços de texto; o resto é ignorado. Descrição curta, o mais importante primeiro.
8. **WanGP sem estilo vira foto.** Sem "Flat 2D anime illustration with thick black outlines, not realistic, not a photo, not 3D." no começo, a cena saiu realista.
9. **Personagem muda de cara.** Comece cada cena do mesmo quadro de base ou do último quadro da cena anterior.
10. **Whisper ouve palavra parecida** ("sync" virou "sink"). Antes de refazer uma tomada, confira se o erro é da voz ou do ouvido.
11. **Efeito sonoro por baixo da fala.** Ruído de vento, onda quadrada (som de videogame antigo) e cliques repetidos por baixo da voz soam como a voz distorcendo. Deixe efeito só nas trocas de cena, curto e macio.

## Para a IA que vai te guiar
Copie o bloco abaixo para o seu assistente de IA, junto com este arquivo.

```
Você vai me ajudar a instalar, no meu Windows, as cinco ferramentas deste guia (SDXL, WanGP, Chatterbox pt-BR, Whisper e FFmpeg).
Regras:
1. Antes de tudo, confira o meu PC: rode nvidia-smi e me diga a placa, a memória de vídeo e a RAM. Se não tiver NVIDIA com 6 GB ou mais, pare e me explique.
2. Um passo por vez, na ordem do guia. Depois de cada passo, rode o teste do passo e me mostre o resultado antes de seguir.
3. Cada ferramenta na sua pasta e no seu ambiente do Python. Não misture.
4. Os comandos de instalação mudam. Antes de cada um, confira a página oficial da ferramenta e me avise se mudou.
5. Nunca rode duas ferramentas pesadas ao mesmo tempo.
6. Nunca me peça senha, token ou chave no chat. Estes modelos são públicos e não precisam de conta.
7. Se der erro, pare, me mostre a mensagem e explique em palavras simples antes de tentar outra coisa.
8. No fim, faça o teste de ponta a ponta do passo 6 e me entregue o final.mp4.
```

## Modelo para copiar

**Pastas**
```
C:\estudio\imagem   (SDXL)        C:\estudio\voz      (Chatterbox)
C:\estudio\wan2gp   (WanGP)       C:\estudio\whisper  (Whisper)
C:\estudio\saida    (png, mp4, wav e o final)
```

**Imagem (SDXL, placa de 6 GB)**
```python
import torch
from diffusers import StableDiffusionXLPipeline, AutoencoderKL
vae = AutoencoderKL.from_pretrained("madebyollin/sdxl-vae-fp16-fix", torch_dtype=torch.float16)
pipe = StableDiffusionXLPipeline.from_pretrained("stabilityai/stable-diffusion-xl-base-1.0", vae=vae,
        torch_dtype=torch.float16, variant="fp16", use_safetensors=True)
pipe.enable_sequential_cpu_offload()
img = pipe("steampunk brass robot at a desk, orange light, cinematic", width=768, height=1344,
           num_inference_steps=30, generator=torch.Generator("cpu").manual_seed(1)).images[0]
img.save(r"C:\estudio\saida\cena01.png")
```

**Voz em português do Brasil (Chatterbox, pacote pt-BR)**
```python
import torch, torchaudio as ta
from pathlib import Path
from huggingface_hub import snapshot_download, hf_hub_download
from safetensors.torch import load_file
from chatterbox.mtl_tts import ChatterboxMultilingualTTS, Conditionals
from chatterbox.models.t3 import T3
from chatterbox.models.t3.modules.t3_config import T3Config
from chatterbox.models.s3gen import S3Gen
from chatterbox.models.tokenizers import MTLTokenizer
from chatterbox.models.voice_encoder import VoiceEncoder

dev = "cuda"
base = Path(snapshot_download("ResembleAI/chatterbox", allow_patterns=["ve.pt", "grapheme_mtl_merged_expanded_v1.json", "conds.pt"]))
ve = VoiceEncoder(); ve.load_state_dict(torch.load(base / "ve.pt", weights_only=True)); ve.to(dev).eval()
t3 = T3(T3Config.multilingual()); t3.load_state_dict(load_file(hf_hub_download("ResembleAI/Chatterbox-Multilingual-pt-br", "t3_pt_br.safetensors"))); t3.to(dev).eval()
s3 = S3Gen(); s3.load_state_dict(load_file(hf_hub_download("ResembleAI/Chatterbox-Multilingual-pt-br", "s3gen_v3.safetensors")), strict=False); s3.to(dev).eval()
tok = MTLTokenizer(str(base / "grapheme_mtl_merged_expanded_v1.json"))
conds = Conditionals.load(base / "conds.pt").to(dev) if (base / "conds.pt").exists() else None
tts = ChatterboxMultilingualTTS(t3, s3, ve, tok, dev, conds=conds)

wav = tts.generate("Todo vídeo começa com uma boa frase.", language_id="pt",
                   audio_prompt_path=r"C:\estudio\voz\minha_voz.wav", exaggeration=0.6, cfg_weight=0.5)
ta.save(r"C:\estudio\saida\voz01.wav", wav, tts.sr)
```

**Conferência (Whisper)**
```
whisper C:\estudio\saida\voz01.wav --model small --language pt
```

**Montagem para Reels, TikTok e Shorts (FFmpeg)**
```
ffmpeg -i cena01.mp4 -i voz01.wav -vf "scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920" ^
  -c:v libx264 -pix_fmt yuv420p -r 30 -af "loudnorm=I=-14:TP=-1.5:LRA=11" -c:a aac -b:a 192k -shortest final.mp4
```

---
TrustForge Solutions · https://t-forge.net