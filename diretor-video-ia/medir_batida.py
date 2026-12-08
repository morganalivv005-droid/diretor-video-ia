"""Mede BPM, batidas, tempos fortes e trocas de energia de uma música.

Instalar uma vez (Mac ou Linux):
    python3 -m venv ~/venvs/librosa
    ~/venvs/librosa/bin/pip install librosa
Usar:
    ~/venvs/librosa/bin/python medir_batida.py musica.mp3 128
O segundo número é o BPM que o site da música informa (opcional).
Saída: musica.batidas.json ao lado do arquivo + resumo no terminal.
Feito para funcionar mesmo colado sem o recuo do começo das linhas.
"""
import json
import sys
from pathlib import Path

import librosa
import numpy as np

arq = Path(sys.argv[1])
bpm_esperado = float(sys.argv[2]) if len(sys.argv) > 2 else None

y, sr = librosa.load(arq, sr=22050, mono=True)
dur = len(y) / sr

# separa a parte percussiva: a batida fica mais limpa
y_perc = librosa.effects.percussive(y)
onset_env = librosa.onset.onset_strength(y=y_perc, sr=sr)
kw = {"start_bpm": bpm_esperado} if bpm_esperado else {}
tempo, beats = librosa.beat.beat_track(
    onset_envelope=onset_env, sr=sr, units="time", **kw)
tempo = float(np.atleast_1d(tempo)[0])

# o beat_track marca ~35 ms depois do ataque real do bumbo:
# puxa a grade para o início do ataque (até 80 ms antes ou 40 ms depois)
y44, sr44 = librosa.load(arq, sr=44100, mono=True)
env_fino = librosa.onset.onset_strength(y=y44, sr=sr44, hop_length=128)
ataques = librosa.onset.onset_detect(
    onset_envelope=env_fino, sr=sr44, hop_length=128,
    units="time", backtrack=True)
# um deslocamento só para a grade toda (mediana);
# ajustar batida por batida gruda no chimbal e quebra a fase
difs = [ataques[np.argmin(np.abs(ataques - b))] - b
        for b in beats] if len(ataques) else []
difs = [d for d in difs if -0.08 <= d <= 0.04]
atraso = float(np.median(difs)) if difs else 0.0
beats = [round(float(b + atraso), 3) for b in beats]

# corte 1 quadro (30 fps) antes do ataque: o corte parece cair junto da batida
ADIANTAR = 1 / 30

# tempo forte: em 4/4, a fase (0 a 3) cujas batidas têm mais grave
S = np.abs(librosa.stft(y))
freqs = librosa.fft_frequencies(sr=sr)
grave = S[freqs < 150].sum(axis=0)

# energia de uma batida = média do grave nos ~90 ms depois dela
quadro = lambda t: int(librosa.time_to_frames(t, sr=sr))
energia = lambda t: (float(grave[quadro(t):quadro(t) + 4].mean())
                     if quadro(t) < len(grave) else 0.0)
media_fase = lambda k: np.mean([energia(b) for b in beats[k::4]] or [0])
fase = max(range(4), key=media_fase)
fortes = beats[fase::4]

# seções: onde a energia muda de patamar (drop, quebra, volta)
rms = librosa.feature.rms(y=y)[0]
t_rms = librosa.times_like(rms, sr=sr)
janela = int(sr / 512 * 2)  # ~2 s
suave = np.convolve(rms, np.ones(janela) / janela, mode="same")
nivel = suave / suave.max()
pontos = list(zip(t_rms[::janela], nivel[::janela]))
estados = ["alta" if n > 0.66 else "media" if n > 0.33 else "baixa"
           for _, n in pontos]
trocas = [i for i, e in enumerate(estados) if i == 0 or e != estados[i - 1]]
# encaixa cada troca no tempo forte mais próximo
perto = lambda t: min(fortes, key=lambda b: abs(b - t)) if fortes else t
secoes = [{"t": round(float(perto(pontos[i][0])), 3), "energia": estados[i]}
          for i in trocas]

saida = {
    "arquivo": arq.name,
    "duracao_s": round(dur, 3),
    "bpm_medido": round(tempo, 2),
    "bpm_esperado": bpm_esperado,
    "batidas": beats,
    "tempos_fortes": fortes,
    "nota": "cortar nos campos corte_* (1 quadro antes do ataque)",
    "corte_batidas": [round(b - ADIANTAR, 3) for b in beats],
    "corte_tempos_fortes": [round(b - ADIANTAR, 3) for b in fortes],
    "secoes": secoes,
}
dest = arq.with_suffix(".batidas.json")
dest.write_text(json.dumps(saida, indent=1, ensure_ascii=False))

intervalos = np.diff(beats)
print(f"duração {dur:.1f} s | BPM medido {tempo:.1f}"
      f" (esperado {bpm_esperado}) | grade corrigida em {atraso * 1000:.0f} ms")
print(f"{len(beats)} batidas, {len(fortes)} tempos fortes;"
      f" desvio {intervalos.std() * 1000:.1f} ms")
print("tempos fortes:", fortes[:8])
print("seções:", secoes)
print("salvo em", dest)
