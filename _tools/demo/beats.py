"""Demonstration only (11 Dec 2026): ways of making Microsoft voices sound the twelve beats of an alexandrine."""
import asyncio, subprocess, os, edge_tts
REMY, HENRI = 'fr-FR-RemyMultilingualNeural', 'fr-FR-HenriNeural'
O = 'out'; os.makedirs(O, exist_ok=True); os.makedirs('tmp', exist_ok=True)
LINE = "Il quitte le soleil, le ciel bleu de Provence,"
SYL_A = ["Il", "quit", "teu", "leu", "so", "leil", "leu", "ciel", "bleu", "deu", "Pro", "vence"]
SYL_B = ["Il", "kit", "te", "le", "so", "lèye", "le", "ciel", "bleu", "de", "pro", "vansse"]
async def say(text, voice, path, rate='+0%'):
    await edge_tts.Communicate(text, voice, rate=rate).save(path)
def sil(sec, path): subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'lavfi', '-i', 'anullsrc=r=24000:cl=mono', '-t', str(sec), '-q:a', '4', path], check=True)
def trim(src, dst): subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', src, '-af', 'silenceremove=start_periods=1:start_threshold=-45dB,areverse,silenceremove=start_periods=1:start_threshold=-45dB,areverse', '-ar', '24000', '-ac', '1', dst], check=True)
def join(parts, dst):
    with open('tmp/list.txt', 'w') as f:
        for p in parts: f.write("file '%s'\n" % os.path.abspath(p))
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'concat', '-safe', '0', '-i', 'tmp/list.txt', '-ar', '24000', '-ac', '1', dst], check=True)
async def beats(syl, voice, gap, name):
    parts = []
    for i, s in enumerate(syl):
        r, t = 'tmp/%s_%d_r.mp3' % (name, i), 'tmp/%s_%d.mp3' % (name, i)
        await say(s, voice, r); trim(r, t); parts.append(t)
        if i < len(syl) - 1: parts.append('tmp/gap%s.mp3' % ('cesure' if i == 5 else ''))
    join(parts, '%s/%s.mp3' % (O, name))
async def main():
    sil(0.32, 'tmp/gap.mp3'); sil(0.9, 'tmp/gapcesure.mp3'); sil(0.8, 'tmp/half.mp3')
    await say(LINE, REMY, O + '/1 normal reading Remy.mp3')
    await say(LINE, REMY, O + '/2 slower reading Remy.mp3', rate='-25%')
    await say("Il quitte le soleil,", REMY, 'tmp/h1.mp3'); await say("le ciel bleu de Provence,", REMY, 'tmp/h2.mp3')
    trim('tmp/h1.mp3', 'tmp/h1t.mp3'); trim('tmp/h2.mp3', 'tmp/h2t.mp3')
    join(['tmp/h1t.mp3', 'tmp/half.mp3', 'tmp/h2t.mp3'], O + '/3 two half-lines with a pause at the cesure Remy.mp3')
    await beats(SYL_A, HENRI, 0.32, '4 twelve beats one by one Henri')
    await beats(SYL_B, HENRI, 0.32, '5 twelve beats one by one Henri other spellings')
    await beats(SYL_A, REMY, 0.32, '6 twelve beats one by one Remy')
    await say("Il - quit - teu - leu - so - leil ; leu - ciel - bleu - deu - Pro - vence.", REMY, O + '/7 one recording with the syllables separated Remy.mp3', rate='-20%')
    for f in sorted(os.listdir(O)): print(f)
asyncio.run(main())
