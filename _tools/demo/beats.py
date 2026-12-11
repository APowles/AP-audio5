"""Demonstration for approval (11 Dec 2026): every Alexandrine workshop line, recorded twice.
E = syllable by syllable (Henri, 75%, longer pause at the cesure); A = whole line, slower (Remy, 75%, counted silent e respelled)."""
import asyncio, subprocess, os, edge_tts
REMY, HENRI = 'fr-FR-RemyMultilingualNeural', 'fr-FR-HenriNeural'
O = 'out4'; os.makedirs(O, exist_ok=True); os.makedirs('tmp', exist_ok=True)
# (file name, cesure after syllable n or 0, syllables as spoken, whole-line text for A)
L = [
 ("01 Il quitte le soleil", 6, "Il qui teuh leuh so leil leuh ciel bleu deuh Pro vence", "Il qui teuh le soleil, le ciel bleu de Provence,"),
 ("02 Un homme riche et seul", 6, "Un o meuh ri chet seul un jeu neuh sans em ploi", "Un o meuh riche et seul, un jeu neuh sans emploi."),
 ("03 Philippe grace a Driss", 6, "Fi li peuh grâ sa Driss reuh nè ta lè gzis tance", "Fili peuh, grâce à Driss, renaît à l’existence."),
 ("04 Il part pour le Nord froid", 6, "Il part pour leuh Nord froid sans zès poir é sans chance", "Il part pour le Nord froid, sans espoir et sans chance."),
 ("05 Mais le Nord a des coeurs", 6, "Mais leuh Nord a dé cœurs plus chauds queuh leuh so leil", "Mais le Nord a des cœurs plus chauds que le soleil,"),
 ("06 Et ses amis lui font", 6, "É sé za mis lui font un na keuil sans pa reil", "Et ses amis lui font un accueil sans pareil,"),
 ("07 Quiz 10 syllables Il part pour le Nord", 0, "Il part pour leuh Nord sans zès poir ni chance", "Il part pour le Nord, sans espoir ni chance."),
 ("08 Quiz 8 syllables Il quitte le soleil du Sud", 0, "Il qui teuh leuh so leil du Sud", "Il qui teuh le soleil du Sud."),
 ("09 Quiz 13 syllables sans amis", 0, "Il part pour leuh Nord sans zès poir sans za mis sans chance", "Il part pour le Nord, sans espoir, sans amis, sans chance."),
 ("10 Quiz 12 Nicolas est petit", 6, "Ni co la zè peu ti mais son cœur è très grand", "Nicolas est petit, mais son cœur est très grand,"),
 ("11 Cesure Avec ses bons copains", 6, "A vec sé bons co pains il ri é il a prend", "Avec ses bons copains, il rit et il apprend."),
 ("12 Driss Prenez le temps poets count 14", 0, "Preuh né leuh temps peu tê treuh deuh li reuh no treuh slo gan", "Prenez le temps, peut-être, de lire notre slogan."),
]
def sil(sec, path): subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'lavfi', '-i', 'anullsrc=r=24000:cl=mono', '-t', str(sec), '-q:a', '4', path], check=True)
def trim(src, dst): subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', src, '-af', 'silenceremove=start_periods=1:start_threshold=-50dB,areverse,silenceremove=start_periods=1:start_threshold=-50dB,areverse', '-ar', '24000', '-ac', '1', dst], check=True)
def join(parts, dst):
    with open('tmp/list.txt', 'w') as f:
        for p in parts: f.write("file '%s'\n" % os.path.abspath(p))
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'concat', '-safe', '0', '-i', 'tmp/list.txt', '-ar', '24000', '-ac', '1', dst], check=True)
CACHE = {}
async def syl(s):
    if s not in CACHE:
        n = len(CACHE); r, t = 'tmp/s%d_r.mp3' % n, 'tmp/s%d.mp3' % n
        await edge_tts.Communicate(s, HENRI, rate='-25%').save(r); trim(r, t); CACHE[s] = t
    return CACHE[s]
async def main():
    sil(0.4, 'tmp/gap.mp3'); sil(0.9, 'tmp/gapc.mp3'); sil(0.3, 'tmp/lead.mp3')
    for name, ces, sy, whole in L:
        ss = sy.split(); parts = ['tmp/lead.mp3']
        for i, s in enumerate(ss):
            parts.append(await syl(s))
            if i < len(ss) - 1: parts.append('tmp/gapc.mp3' if ces and i + 1 == ces else 'tmp/gap.mp3')
        join(parts, '%s/%s - E syllables.mp3' % (O, name))
        await edge_tts.Communicate(whole, REMY, rate='-25%').save('%s/%s - A slower.mp3' % (O, name))
        print(name, len(ss))
asyncio.run(main())
