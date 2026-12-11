"""Demonstration only (11 Dec 2026): slower reading (75%) with the counted silent e respelled."""
import asyncio, os, edge_tts
REMY = 'fr-FR-RemyMultilingualNeural'
O = 'out2'; os.makedirs(O, exist_ok=True)
V = [("A Il qui teuh le soleil", "Il qui teuh le soleil, le ciel bleu de Provence,"),
     ("B Il quit teuh le soleil", "Il quit teuh le soleil, le ciel bleu de Provence,"),
     ("C Il quitte euh le soleil", "Il quitteuh le soleil, le ciel bleu de Provence,"),
     ("D Il qui teuh leu soleil", "Il qui teuh leu soleil, leu ciel bleu deu Provence,")]
async def main():
    for name, text in V:
        await edge_tts.Communicate(text, REMY, rate='-25%').save('%s/%s slower Remy.mp3' % (O, name))
    print(os.listdir(O))
asyncio.run(main())
