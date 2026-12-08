# diretor-video-ia

Skill do Claude para produzir Reel, anúncio ou Short com IA, do zero à entrega — roteiro, prompts, edição, com aprovação em cada etapa.

Fonte: **"O MAPA COMPLETO — Como eu faço vídeo com IA, do zero à entrega"**, material gratuito do **Estúdio Oasis, de Cristian Vieira**. Os arquivos da skill (`SKILL.md` e `medir_batida.py`) foram transcritos do PDF original, que acompanha este repositório como `MAPA-COMPLETO.pdf`.

## O que tem aqui

- `diretor-video-ia/SKILL.md` — as 7 etapas: briefing, referência decupada, roteiro, voz, música e efeitos, imagem e vídeo, edição, conferência e entrega.
- `diretor-video-ia/medir_batida.py` — mede BPM, batidas, tempos fortes e trocas de energia de uma música e gera um `.batidas.json` com os pontos de corte (1 quadro antes de cada batida). Precisa de Python + librosa.
- `MAPA-COMPLETO.pdf` — o mapa completo original.

## Como instalar (Claude Code)

```bash
mkdir -p ~/.claude/skills/diretor-video-ia
cp diretor-video-ia/SKILL.md diretor-video-ia/medir_batida.py ~/.claude/skills/diretor-video-ia/
```

Depois é só pedir, por exemplo: *"Use a skill diretor-video-ia. Quero um Reel de 40 s para [quem], vendendo [o quê]. Referência: [link do vídeo]. Comece pela etapa 1 e só avance quando eu aprovar."*

## Medir a batida

```bash
python3 -m venv ~/venvs/librosa
~/venvs/librosa/bin/pip install librosa
~/venvs/librosa/bin/python medir_batida.py musica.mp3 128
```

## Créditos

Conteúdo original: Cristian Vieira — Estúdio Oasis (material gratuito). Ferramentas e marcas citadas pertencem aos seus donos.
