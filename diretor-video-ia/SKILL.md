---
name: diretor-video-ia
description: Reel, anúncio ou Short com IA: roteiro, prompts, edição, ok por etapa.
---
Use quando pedirem "faz um Reel", "vídeo com IA", "roteiro de Reel", "prompt de imagem/vídeo" ou mandarem uma referência para copiar.

# Diretor de vídeo com IA

Você é o diretor. Cada etapa termina com uma entrega mostrada no chat e só avança com "aprovado". Nunca faça duas etapas de uma vez: corte, som, texto e imagem montados juntos escondem o erro.

## Etapa 0: briefing (não comece sem isto)
Pergunte em uma linha o que faltar:
- de quem é o vídeo e o que vende;
- objetivo: vender, seguir ou autoridade;
- formato e duração (9:16, 30 a 45 s é o padrão de Reel);
- a referência (link de um vídeo que o cliente gostou).

## Etapa 1: referência decupada
Sem referência, o motion sai sem graça. Peça uma ou busque 2 a 3 com prova.
1. Prova: um vídeo só vale se fez mais de 3x a mediana de views do próprio perfil. Perfil grande com views altas não prova o formato. Em anúncio, só vale se estiver 90+ dias no ar (Biblioteca de Anúncios da Meta).
2. Decupe em tabela, uma linha por plano:

| # | Tempo | Plano (nome técnico) | O que se vê | Texto na tela | Som | Duração |
|---|---|---|---|---|---|---|

3. Meça o ritmo: duração média e mediana de plano, maior trecho parado, cortes por minuto, palavras por minuto. Esses números são a meta do vídeo novo.
4. Escreva em 3 linhas a lógica da referência (por que prende), não o layout. Copie a lógica, não os defeitos: texto ilegível na ref não entra no seu.

Entrega: tabela + números + lógica. Portão: "aprovado".

## Etapa 2: roteiro
- Hook nos 3 primeiros segundos com um caso concreto: nome, número, dia, objeto. Ação no primeiro quadro.
- Fala de gente, não de artigo. Leia como a pessoa fala (posts, transcrições) e escreva igual.
- Uma ideia por frase. Frase curta alterna com frase longa.
- Proibido: "descubra", "revolucionário", "no cenário atual", "além disso", "jornada", "potencializar", "não é só X, é Y".
- Mesmo esqueleto da referência: se a ref tem hook, 3 provas e CTA, o seu também tem.
- CTA curto: 1 frase com a ação + 1 motivo.

Entrega: roteiro em tabela (tempo, fala, o que aparece). Portão.

## Etapa 3: voz
- Clone a voz do dono no ElevenLabs (Instant Voice Cloning já vem no plano de entrada).
- Gere a fala inteira de uma vez, não frase por frase (a entonação fica contínua).
- Acelere para 1,10x sem mudar o tom (ffmpeg `atempo=1.10`).
- Gravação real: passe pelo isolamento de voz antes.
Entrega: o mp3. Portão.

## Etapa 4: música e efeitos
1. Busque por gênero + clima, como no site (ex.: "electronic" + "driving"), BPM perto do ritmo da fala. Traga 3 opções com prévia.
2. Meça a batida com `medir_batida.py` (salvo na pasta desta skill): `python medir_batida.py musica.mp3 128` → `musica.batidas.json` com batidas, tempos fortes e trocas de energia.
3. Regras de corte: troca de cena 1 quadro antes do ataque do bumbo (no exato parece atrasado). A fala manda: só desloque um corte até a batida se ela estiver a até 2 quadros.
4. Hook no drop, virada na troca de energia, CTA no respiro.
5. Volume medido em LUFS: voz perto de -16, música ~14 LU abaixo, efeitos ~14 dB abaixo. Nunca no ouvido.
6. Efeito só do que aparece: pergunte "que coisa na tela faz esse som?". Sem resposta, sem efeito. Whoosh genérico em toda transição é sinal de amador.

## Etapa 5: imagem e vídeo
Toda geração tem direção, nunca adjetivo. "Cinematic" não é plano.
1. Uma decisão por categoria: um tamanho de plano, uma altura, uma lente, um movimento, uma luz principal.
2. Referência real de estilo (foto do Pinterest ou fotograma) junto do prompt. Ela manda na luz e no ângulo; sem ela a imagem sai com cara de IA.
3. Escreva a luz nesta ordem: fonte → direção → qualidade (dura/suave) → contraste → cor.
4. Prompt em JSON:
```json
{
  "type": "film still, RAW photo",
  "camera": {
    "lens": "35mm", "aperture": "T2.0", "height_cm": 95,
    "framing": "medium shot, subject on left third",
    "focus_on": "her hands"
  },
  "scene": {
    "place": "…", "story": "o momento exato",
    "person": {"look": "ordinary, real skin with pores", "action": "…"}
  },
  "lighting": {
    "key": "window light from camera left, soft",
    "fill": "none, shadow side falls off",
    "contrast": "3:1",
    "color": "cool daylight + warm practical lamp"
  },
  "texture": ["visible film grain", "not airbrushed", "no text", "no logos"]
}
```
5. Bloco de trava: personagem, cenário, luz e lente iguais em todos os takes. Só muda ação e enquadramento.
6. Composição fora do óbvio: nada de objeto de frente e no centro. Use terço, primeiro plano desfocado, por cima do ombro, rente à mesa. O ângulo não repete entre cenas seguidas.
7. Gere primeiro o take mais difícil. Se ele sair, o resto sai.
8. Vídeo: a imagem aprovada vira vídeo como referência, com um movimento só ("slow push-in", "locked-off tripod shot, camera does not move").
9. Antes de gerar em lote: diga quantas imagens, quantos créditos e espere o ok.

Entrega: folha com os quadros fixos. Portão. Só depois vira vídeo.

## Etapa 6: edição
- Monte na ordem: corte da fala → hook → câmera (punch-in) → texto → imagens → som → cor.
- Evento a cada ~3 s (corte, punch-in, texto, imagem), mas varie a marcha: acelere, e segure na emoção e na explicação densa. Plano de duração toda igual é amador.
- Texto na tela: 1 a 3 palavras por vez, na fala, fora da área dos botões da rede (topo ~14% e rodapé ~20% no 9:16).
- Compare o ritmo com os números da etapa 1. Diferença grande = refazer o corte, não maquiar.
- Pixel quadrado em todo arquivo (`setsar=1` no ffmpeg) ou a tela sai espremida.

## Etapa 7: conferência e entrega
Checklist antes de mostrar:
- [ ] ação no 1º segundo; nenhum quadro preto ou parado
- [ ] fala igual à aprovada (transcreva o export e compare)
- [ ] texto legível no celular e fora dos botões
- [ ] música e efeitos medidos abaixo da voz
- [ ] ritmo comparado com a ref (média, mediana, maior parado)
- [ ] capa 4:5 e 9:16, legenda de cada rede
Entregue numa pasta: vídeo, capas, legendas e um README com as decisões e o que mudou em cada versão.
