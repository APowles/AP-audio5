"""Demonstration only (11 Dec 2026): one syllable at a time, Andrew's respelling (qui teuh)."""
import asyncio, subprocess, os, edge_tts
REMY, HENRI = 'fr-FR-RemyMultilingualNeural', 'fr-FR-HenriNeural'
O = 'out3'; os.makedirs(O, exist_ok=True); os.makedirs('tmp', exist_ok=True)
S1 = ["Il", "qui", "teuh", "leuh", "so", "leil", "leuh", "ciel", "bleu", "deuh", "Pro", "vence"]
S2 = ["Ile", "qui", "teuh", "leuh", "so", "leil", "leuh", "ciel", "bleu", "deuh", "Pro", "vence"]
def sil(sec, path): subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'lavfi', '-i', 'anullsrc=r=24000:cl=mono', '-t', str(sec), '-q:a', '4', path], check=True)
def trim(src, dst): subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', src, '-af', 'silenceremove=start_periods=1:start_threshold=-50dB,areverse,silenceremove=start_periods=1:start_threshold=-50dB,areverse', '-ar', '24000', '-ac', '1', dst], check=True)
def join(parts, dst):
    with open('tmp/list.txt', 'w') as f:
        for p in parts: f.write("file '%s'\n" % os.path.abspath(p))
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'concat', '-safe', '0', '-i', 'tmp/list.txt', '-ar', '24000', '-ac', '1', dst], check=True)
async def beats(syl, voice, name):
    parts = ['tmp/lead.mp3']
    for i, s in enumerate(syl):
        r, t = 'tmp/%s_%d_r.mp3' % (name, i), 'tmp/%s_%d.mp3' % (name, i)
        await edge_tts.Communicate(s, voice, rate='-25%').save(r); trim(r, t); parts.append(t)
        if i < len(syl) - 1: parts.append('tmp/gap%s.mp3' % ('cesure' if i == 5 else ''))
    join(parts, '%s/%s.mp3' % (O, name))
async def main():
    sil(0.4, 'tmp/gap.mp3'); sil(0.9, 'tmp/gapcesure.mp3'); sil(0.3, 'tmp/lead.mp3')
    await beats(S1, HENRI, 'E syllable by syllable Henri qui teuh')
    await beats(S1, REMY, 'F syllable by syllable Remy qui teuh')
    await beats(S2, HENRI, 'G syllable by syllable Henri Ile qui teuh')
    print(os.listdir(O))
asyncio.run(main())
