"""Word-level highlighted captions (faster-whisper -> ASS). Usage: make_ass(video, out_ass, lang=None)
Shows 3-word chunks in the black bottom band (y~1745), active word highlighted yellow."""
from faster_whisper import WhisperModel
_M = None
def _model():
    global _M
    if _M is None: _M = WhisperModel('small', device='cpu', compute_type='int8')
    return _M
def _t(s):
    h=int(s//3600); m=int(s%3600//60); sec=s%60
    return '%d:%02d:%05.2f'%(h,m,sec)
HEAD = """[Script Info]
ScriptType: v4.00+
PlayResX: 1080
PlayResY: 1920
WrapStyle: 2

[V4+ Styles]
Format: Name,Fontname,Fontsize,PrimaryColour,SecondaryColour,OutlineColour,BackColour,Bold,Italic,Underline,StrikeOut,ScaleX,ScaleY,Spacing,Angle,BorderStyle,Outline,Shadow,Alignment,MarginL,MarginR,MarginV,Encoding
Style: Cap,DejaVu Sans,58,&H00FFFFFF,&H00FFFFFF,&H00000000,&H00000000,1,0,0,0,100,100,0,0,1,5,0,2,40,40,115,1

[Events]
Format: Layer,Start,End,Style,Name,Effect,Text
"""
def make_ass(video, out_ass, lang=None, chunk=3, max_t=None):
    segs, info = _model().transcribe(video, word_timestamps=True, language=lang, vad_filter=False)
    words = [(w.word.strip(), float(w.start), float(w.end)) for s in segs for w in (s.words or []) if w.word.strip()]
    lines = []
    for i in range(0, len(words), chunk):
        grp = words[i:i+chunk]
        for j, (w, s, e) in enumerate(grp):
            end = grp[j+1][1] if j+1 < len(grp) else e
            end = max(end, s+0.12)
            txt = ' '.join(('{\\c&H0000FFFF&}%s{\\c&H00FFFFFF&}' % x[0].upper()) if k == j else x[0].upper() for k, x in enumerate(grp))
            lines.append('Dialogue: 0,%s,%s,Cap,,,%s' % (_t(s), _t(end), txt))
    open(out_ass, 'w', encoding='utf8').write(HEAD + '\n'.join(lines) + '\n')
    return info.language, len(words)
