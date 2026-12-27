"""Run every job in jobs/*.json that has no jobs/<name>.done.json yet.

Job types
- audition: find Australian voices, render one test line in each, publish auditions/index.html
- episode:  render every line (English + Latin, each speaker in their own voice), build
            a = English then Latin x 3, b = Latin only x 3 (optional c = long Latin loop), add them to the feed. Voices can be IDs or "name:<exact voice name>" (looked up in My Voices).
"""
import glob, json, os, re, sys, hashlib, html, datetime, traceback, subprocess
sys.path.insert(0, os.path.dirname(__file__))
import el, audio
from smart import smart

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)
BASE = 'https://pjbran.github.io/sermones-feed'
MUSIC = {'v5': 'pipeline/music/v5-hammock-loop.mp3', 'v4': 'pipeline/music/v4-open-brushes-loop.mp3',
         'v1': 'pipeline/music/v1-sunday-morning-loop.mp3', 'none': None}
log = el.log


def clip(voice, text, stability=0.2):
    """Render one line once; cached in clips/ by voice + text, so re-mixing costs nothing."""
    h = hashlib.sha1(f'{voice}|{text}|{stability}'.encode()).hexdigest()[:16]
    p = f'clips/{h}.mp3'
    if not os.path.exists(p):
        os.makedirs('clips', exist_ok=True)
        el.tts(voice, text, p, stability=stability)
        log('  rendered:', text[:60])
    return audio.norm(audio.trim(audio.load(p)))  # (debreath removed 19 Oct: it made hard snips)


def fast(t, on=True):
    return ('[quickly] ' + t) if on and el.pick_model() in ('eleven_v3', 'eleven_v4') else t


# ---------------- audition ----------------
def run_audition(job):
    en = job.get('en', "Hey! Are you out walking already? I got up early this morning.")
    la = job.get('la', 'Salvē! Iam ambulās? Mātūrē surrēxī. Hōram, līberī, surrēxērunt.')
    cands = []
    for v in el.my_voices():
        lab = v.get('labels') or {}
        if 'austral' in (lab.get('accent') or '').lower() and 'australian man' not in v.get('name', '').lower():
            cands.append({'name': v['name'], 'voice_id': v['voice_id'], 'gender': lab.get('gender', '?'), 'src': 'mine'})
    for g, n in (('female', job.get('female', 3)), ('male', job.get('male', 2))):
        have = sum(1 for c in cands if c['gender'] == g)
        for v in el.shared_voices(g, n=n + have)[: max(0, n)]:
            if any(c['name'].startswith(v['name']) for c in cands):
                continue
            vid = el.add_shared(v)
            if vid:
                cands.append({'name': v['name'], 'voice_id': vid, 'gender': g, 'src': 'library',
                              'desc': (v.get('description') or '')[:120]})
    os.makedirs('auditions', exist_ok=True)
    rows = []
    for c in cands:
        try:
            x = audio.np.concatenate([clip(c['voice_id'], fast(en)), audio.sil(0.35), clip(c['voice_id'], fast(smart(la)))])
            slug = ''.join(ch for ch in c['name'].lower() if ch.isalnum())[:24] or c['voice_id'][:8]
            out = f'auditions/{c["gender"]}-{slug}.mp3'
            audio.save_mp3(audio.np.concatenate([audio.sil(0.3), x, audio.sil(0.5)]), out, {'title': f'Audition · {c["name"]}'})
            rows.append((c, out))
            log('audition ok:', c['name'], c['gender'], c['voice_id'])
        except Exception as e:
            log('audition failed:', c['name'], e)
    items = ''.join(f'<li><b>{html.escape(c["name"])}</b> · {c["gender"]}<br><small>{html.escape(c.get("desc", ""))}</small><br>'
                    f'<audio controls preload="none" src="{os.path.basename(p)}"></audio><br><code>{c["voice_id"]}</code></li>'
                    for c, p in rows)
    open('auditions/index.html', 'w').write(
        '<!doctype html><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">'
        '<meta name="robots" content="noindex"><title>Voice auditions</title>'
        '<style>body{font:16px/1.5 system-ui;max-width:560px;margin:24px auto;padding:0 16px;background:#1f3a38;color:#f4ecdc}'
        'li{margin:0 0 18px}audio{width:100%}code{font-size:11px;opacity:.6}</style>'
        f'<h1>Voice auditions</h1><p>"{html.escape(en)}" then <i>{html.escape(la)}</i></p><ol>{items}</ol>')
    json.dump([{**c, 'file': p} for c, p in rows], open('auditions/voices.json', 'w'), indent=1)
    if not rows:
        raise RuntimeError('No auditions rendered (see the log above; the API key may need Voices: Read and Write).')
    return {'auditions': len(rows), 'page': f'{BASE}/auditions/'}


# ---------------- sound test ----------------
def run_test(job):
    """Render the same few lines in several ways and publish tests/<name>/index.html to compare by ear."""
    V = resolve_voices({**json.load(open('pipeline/voices.json')), **job.get('voices', {})})
    lines = job['lines']; name = job.get('name', 'test'); st = job.get('stability', 0.5)
    out_dir = f'tests/{name}'; os.makedirs(out_dir, exist_ok=True)
    seq = []  # (who, text, latin?)
    for ln in lines:
        seq += [(ln['who'], ln['en'], False), (ln['who'], smart(ln['la']), True)]
    gaps = [0.35 if i % 2 == 0 else 0.55 for i in range(len(seq))]
    rows = []

    def save(x, key, label):
        f = f'{out_dir}/{key}.mp3'
        audio.save_mp3(audio.np.concatenate([audio.sil(0.4), x, audio.sil(0.6)]), f, {'title': label})
        rows.append((label, os.path.basename(f))); log('test ok:', label)

    def per_line(model, ctx=False, quick=False, cut=True):
        clips = []
        for i, (w, t, la) in enumerate(seq):
            txt = ('[quickly] ' + t) if quick else t
            h = hashlib.sha1(f'{V[w]}|{model}|{txt}|{st}|{ctx}'.encode()).hexdigest()[:16]
            p = f'clips/t-{h}.mp3'
            if not os.path.exists(p):
                body = {'text': txt, 'model_id': model, 'voice_settings': {'stability': st, 'similarity_boost': 0.75}}
                if ctx:
                    if i: body['previous_text'] = seq[i - 1][1]
                    if i + 1 < len(seq): body['next_text'] = seq[i + 1][1]
                r = el.req('POST', f'/text-to-speech/{V[w]}?output_format=mp3_44100_128', json=body)
                if r.status_code != 200:
                    raise RuntimeError(f'{model}: {r.status_code} {r.text[:200]}')
                open(p, 'wb').write(r.content)
            y = audio.norm(audio.load(p))
            clips.append(audio.debreath(y) if cut else y)
        return audio.sequence(list(zip(clips, gaps)), lead=0.2, tail=0.2)[0]

    variants = job.get('variants', ['v4_lines', 'v4_dialogue', 'v2_lines'])
    if any(v.startswith('free') for v in variants):   # Piper: free, no credits
        import free_tts
        FV = {'F': {'en': 'en_GB-jenny_dioco-medium', 'it': 'it_IT-paola-medium'},
              'M': {'en': 'en_GB-alan-medium', 'it': 'it_IT-riccardo-x_low'}}
        def free_seq(en_lang):
            clips = []
            for k, ln in enumerate(lines):
                w = ln['who']
                for txt, lang in ((ln['en'], en_lang), (free_tts.latin_for_italian(ln['la']), 'it')):
                    f = f'{out_dir}/tmp-{k}-{lang}-{len(clips)}.wav'
                    free_tts.say(FV[w][lang], txt, f)
                    clips.append(audio.norm(audio.trim(audio.load(f)))); os.remove(f)
            return audio.sequence(list(zip(clips, gaps)), lead=0.2, tail=0.2)[0]
        def free_latin(conv):
            clips = []
            for ln in lines:
                f = f'{out_dir}/tmp-la-{len(clips)}.wav'
                free_tts.say(FV[ln['who']]['it'], conv(ln['la']), f)
                clips.append(audio.norm(audio.trim(audio.load(f)))); os.remove(f)
            return audio.sequence([(c, 0.6) for c in clips], lead=0.2, tail=0.2)[0]
        if 'free_ipa_voices' in variants:
            for k, vname in enumerate(job.get('ipa_voices', [])):
                try:
                    clips = []
                    for ln in lines:
                        f = f'{out_dir}/tmp-{k}-{len(clips)}.wav'
                        free_tts.say(vname, free_tts.latin_ipa(ln['la'], pad=job.get('pad', True), v_as_v=job.get('v_as_v', False)), f)
                        x = audio.load(f); os.remove(f)
                        clips.append(audio.norm(audio.trim(x, thr_db=-55, pad=0.12)))   # gentle: never touch speech
                    seqx = audio.sequence([(c, 0.7) for c in clips], lead=0.3, tail=0.3)[0]
                    save(seqx, f'v{k + 1}-{vname}', f'{k + 1} · {vname}')
                except Exception as e:
                    log('voice failed:', vname, repr(e))
        for v in variants:
            try:
                if v == 'free_la_respell':
                    save(free_latin(free_tts.latin_for_italian), 'a-latin-respell', 'A · Now: Italian spelling (what the ladders use)')
                elif v == 'free_la_ipa':
                    save(free_latin(free_tts.latin_ipa), 'b-latin-ipa', 'B · IPA: exact sounds, stress and long vowels')
                elif v == 'free_split':
                    save(free_seq('en'), 'f-free-split', 'FREE 1 · English voice for English, Italian voice for Latin (Piper)')
                elif v == 'free_italian':
                    save(free_seq('it'), 'g-free-italian', 'FREE 2 · Italian voice for both (Piper)')
            except Exception as e:
                log('variant failed:', v, repr(e))
    if 'now' in variants:
        try:
            el._MODEL = el._MODEL or 'eleven_v4'
            save(per_line_cached(V, seq, gaps, job.get('now_stability', 0.5)), 'a-now', 'A · As Ep 3 (v4, [quickly]), breaths cut')
        except Exception as e:
            log('now failed:', e)
    for v in variants:
        try:
            if v == 'v4_lines':
                save(per_line('eleven_v4'), 'b-v4-lines', 'B · Eleven v4, line by line, natural speed, breaths cut')
            elif v == 'v4_dialogue':
                x = None
                for model in ('eleven_v4', 'eleven_v3'):
                    body = {'inputs': [{'text': t, 'voice_id': V[w]} for w, t, la in seq], 'model_id': model,
                            'settings': {'stability': job.get('dialogue_stability', st)}}
                    r = el.req('POST', '/text-to-dialogue?output_format=mp3_44100_128', json=body)
                    if r.status_code == 200:
                        p = f'{out_dir}/raw-dialogue-{model}.mp3'; open(p, 'wb').write(r.content)
                        x = audio.norm(audio.load(p)); x = x if job.get('dialogue_stability') else audio.debreath(x, max_gap=0.55); used = model; break
                    log('dialogue refused', model, r.status_code, r.text[:200])
                if x is not None:
                    save(x, 'c-dialogue', f'NOW · {used} Dialogue mode (as the episodes) · full price' if job.get('dialogue_stability') else f'C · Whole conversation in one go ({used} dialogue), breaths cut')
            elif v == 'flash_lines':  # 20 Oct: the half-price models (0.5 credits a character), no breath cutter
                save(per_line('eleven_flash_v2_5', ctx=True, cut=False), 'e-flash', 'Flash v2.5 · HALF PRICE · line by line')
            elif v == 'turbo_lines':
                save(per_line('eleven_turbo_v2_5', ctx=True, cut=False), 'f-turbo', 'Turbo v2.5 · HALF PRICE · line by line')
            elif v == 'v2_plain':
                save(per_line('eleven_multilingual_v2', ctx=True, cut=False), 'g-v2', 'Multilingual v2 · full price · line by line')
            elif v == 'v2_lines':
                save(per_line('eleven_multilingual_v2', ctx=True), 'd-v2-lines', 'D · Calm narration model (Multilingual v2), line by line, breaths cut')
        except Exception as e:
            log('variant failed:', v, e)
    items = ''.join(f'<li><b>{html.escape(l)}</b><br><audio controls preload="none" src="{f}"></audio></li>' for l, f in rows)
    script = ''.join(f'<li>{html.escape(ln["en"])}<br><i>{html.escape(ln["la"])}</i></li>' for ln in lines)
    open(f'{out_dir}/index.html', 'w').write(
        '<!doctype html><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">'
        '<meta name="robots" content="noindex"><title>Sound test</title>'
        '<style>body{font:16px/1.5 system-ui;max-width:560px;margin:24px auto;padding:0 16px;background:#1f3a38;color:#f4ecdc}'
        'li{margin:0 0 18px}audio{width:100%}small{opacity:.7}</style>'
        f'<h1>Sound test</h1><p>Same lines, different ways. Pick the one that sounds most like two calm people talking.</p><ol>{items}</ol>'
        f'<h2>Script</h2><ol><small>{script}</small></ol>')
    if not rows:
        raise RuntimeError('No test variant rendered.')
    return {'tests': len(rows), 'page': f'{BASE}/{out_dir}/'}


def run_voice_samples(job):
    """27 Oct: short samples to pick voices by ear. Each sample = the same pairs, English voice + Latin voice + model.
    Voice: "piper:<voice>" (free), "name:<my voice / premade name>", "shared:<accent>:female" (library, added once).
    Publishes tests/<name>/index.html."""
    import free_tts
    name = job.get('name', 'voices'); out_dir = f'tests/{name}'; os.makedirs(out_dir, exist_ok=True)
    mine = el.my_voices(); log('my voices:', ', '.join(f"{m.get('name')} [{m.get('category')}]" for m in mine))
    rows, cost = [], 0
    for k, smp in enumerate(job['samples']):
        try:
            clips = []
            for en, la in job['pairs']:
                for txt, spec, is_la in ((en, smp['en'], False), (la, smp['la'], True)):
                    if spec.startswith('piper:'):
                        t = free_tts.latin_ipa(txt, v_as_v=True) if is_la else txt
                        w = f'clips/free/s-{hashlib.sha1((spec + t).encode()).hexdigest()[:12]}.wav'
                        os.makedirs('clips/free', exist_ok=True)
                        if not os.path.exists(w): free_tts.say(spec[6:], t, w)
                        clips.append(audio.norm(audio.trim(audio.load(w), thr_db=-55, pad=0.12)))
                    else:
                        vid = resolve_voices({'x': spec})['x']; t = smart(txt) if is_la else txt
                        mdl = smp.get('model'); st = smp.get('stability', 0.5)
                        pth = f'clips/{hashlib.sha1(f"{vid}|{t}|{st}|{mdl or ""}".encode()).hexdigest()[:16]}.mp3'
                        if not os.path.exists(pth):
                            os.makedirs('clips', exist_ok=True); el.tts(vid, t, pth, stability=st, model=mdl)
                            cost += len(t) * (0.5 if mdl and ('flash' in mdl or 'turbo' in mdl) else 1)
                        clips.append(audio.norm(audio.trim(audio.load(pth), thr_db=-55, pad=0.12)))
            x = audio.sequence([(c, 0.45 if i % 2 == 0 else 0.8) for i, c in enumerate(clips)], lead=0.3, tail=0.5)[0]
            f = f'{out_dir}/s{k + 1}.mp3'
            audio.save_mp3(x, f, {'title': smp['label']}, bitrate='96k', channels=1)
            rows.append((smp['label'], os.path.basename(f))); log('sample ok:', smp['label'])
        except Exception as e:
            log('sample failed:', smp['label'], repr(e)[:300])
    items = ''.join(f'<li><b>{html.escape(l)}</b><br><audio controls preload="none" src="{f}"></audio></li>' for l, f in rows)
    script = ''.join(f'<li>{html.escape(en)}<br><i>{html.escape(la)}</i></li>' for en, la in job['pairs'])
    open(f'{out_dir}/index.html', 'w').write(
        '<!doctype html><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">'
        '<meta name="robots" content="noindex"><title>Voice samples</title>'
        '<style>body{font:16px/1.5 system-ui;max-width:560px;margin:24px auto;padding:0 16px;background:#1f3a38;color:#f4ecdc}'
        'li{margin:0 0 18px}audio{width:100%}small{opacity:.7}</style>'
        f'<h1>Voice samples</h1><p>Same lines in each. Pick by number.</p><ol>{items}</ol>'
        f'<h2>Script</h2><ol><small>{script}</small></ol>')
    log(f'about {int(cost)} credits spent')
    if not rows:
        raise RuntimeError('No sample rendered.')
    return {'samples': len(rows), 'page': f'{BASE}/{out_dir}/', 'credits': int(cost)}


def per_line_cached(V, seq, gaps, st):
    clips = [clip(V[w], '[quickly] ' + t, st) for w, t, la in seq]
    return audio.sequence(list(zip(clips, gaps)), lead=0.2, tail=0.2)[0]


# ---------------- dialogue mode (the Episode 1 recipe) ----------------
def render_dialogue(seq, st):
    """One ElevenLabs dialogue render (whole conversation in one go) with exact times per input.
    seq: [(voice_id, text)]. Cached in clips/d-<hash>.mp3 + .json."""
    import base64
    h = hashlib.sha1(json.dumps([seq, st], ensure_ascii=False).encode()).hexdigest()[:16]
    mp3, js = f'clips/d-{h}.mp3', f'clips/d-{h}.json'
    if not (os.path.exists(mp3) and os.path.exists(js)):
        os.makedirs('clips', exist_ok=True)
        last = ''
        for model, stab in (('eleven_v4', st), ('eleven_v4', 0.5), ('eleven_v3', 0.5)):
            body = {'inputs': [{'text': t, 'voice_id': v} for v, t in seq], 'model_id': model, 'settings': {'stability': stab}}
            r = el.req('POST', '/text-to-dialogue/with-timestamps?output_format=mp3_44100_128', json=body)
            if r.status_code == 200:
                d = r.json()
                open(mp3, 'wb').write(base64.b64decode(d['audio_base64']))
                json.dump({'model': model, 'stability': stab, 'segments': d.get('voice_segments', [])}, open(js, 'w'))
                log('  dialogue rendered:', model, stab, len(seq), 'inputs')
                break
            last = f'{r.status_code} {r.text[:300]}'; log('dialogue refused', model, stab, last)
        else:
            raise RuntimeError('Dialogue render failed: ' + last)
    x = audio.load(mp3); segs = json.load(open(js))['segments']
    spans = []
    for i in range(len(seq)):
        ss = [g for g in segs if g.get('dialogue_input_index') == i]
        if not ss:
            raise RuntimeError(f'No timing for dialogue input {i}: {seq[i][1][:40]}')
        spans.append((min(g['start_time_seconds'] for g in ss), max(g['end_time_seconds'] for g in ss)))
    return split_whole(x, spans)


def split_whole(x, spans):
    """Cut a dialogue render into lines WITHOUT snipping (Patrick, 22 Oct): every cut goes in real silence,
    found on the audio. The text timestamps only say roughly where to look."""
    SR, hop = audio.SR, int(0.01 * audio.SR)
    e = 20 * audio.np.log10(audio.np.array([audio.np.sqrt(audio.np.mean(x[i:i + hop] ** 2)) + 1e-9
                                            for i in range(0, len(x) - hop + 1, hop)]))
    speech = audio.np.percentile(e[e > audio.np.percentile(e, 30)], 70)   # typical speech level of this render
    quiet = speech - 32                                                  # silence = 32 dB below speech
    fr = lambda t: max(0, min(len(e) - 1, int(t / 0.01)))
    def quietest(t0, t1, target):
        """The silence (80 ms or more) nearest to where the timestamps put the change of line;
        else the longest silence; else the quietest frame."""
        a, b = fr(t0), fr(t1)
        if b <= a: return a
        q = list(e[a:b] < quiet) + [False]; runs, start = [], None
        for k, v in enumerate(q):
            if v and start is None: start = k
            if not v and start is not None: runs.append((start, k)); start = None
        good = [r for r in runs if r[1] - r[0] >= 8]
        if good:
            r = min(good, key=lambda r: abs(a + (r[0] + r[1]) / 2 - target / 0.01)); short.append(r[1] - r[0])
            return a + (r[0] + r[1]) // 2
        if runs:
            r = max(runs, key=lambda r: r[1] - r[0]); short.append(r[1] - r[0])
            return a + (r[0] + r[1]) // 2
        short.append(0)
        return a + int(audio.np.argmin(e[a:b]))
    short = []
    cuts = [fr(max(0, spans[0][0] - 0.6)) if spans[0][0] > 0.6 else 0]
    for i in range(len(spans) - 1):
        cuts.append(quietest(max(spans[i][0] + 0.3, spans[i][1] - 0.35), min(spans[i + 1][1] - 0.3, spans[i + 1][0] + 0.6),
                             (spans[i][1] + spans[i + 1][0]) / 2))
    cuts.append(len(e))
    loud = 0
    out = []
    for i in range(len(spans)):
        a, b = cuts[i], cuts[i + 1]
        if i + 1 < len(spans) and e[min(b, len(e) - 1)] > quiet: loud += 1
        seg = e[a:b]; idx = audio.np.where(seg > quiet)[0]              # keep a margin around the sound
        if len(idx):
            a2 = a + max(0, idx[0] - 8); b2 = a + min(len(seg), idx[-1] + 20)   # 80 ms before, 200 ms after the last sound
        else:
            a2, b2 = a, b
        clip = x[a2 * hop:b2 * hop]
        out.append(audio.fade(audio.norm(clip), 15))
    log(f'  split: {len(spans)} lines, cuts not in silence: {loud}, gaps under 80 ms: {sum(1 for b in short if b < 8)}')
    return out


def dialogue_clips(seq, st, max_chars=1800):
    """Split a long conversation into renders under the API's ~2,000 character limit (at line breaks)."""
    out, chunk, n = [], [], 0
    for item in seq:
        if chunk and n + len(item[1]) > max_chars:
            out += render_dialogue(chunk, st); chunk, n = [], 0
        chunk.append(item); n += len(item[1])
    if chunk:
        out += render_dialogue(chunk, st)
    return out


ENGLISH_SPEED = 1.3   # Patrick, 12 Nov 2026: "for future podcast episodes, make English voice 30% faster". Every show but the kids show.
# Sped up after the render (audio.tempo, pitch kept), the way he picked on 3 Nov (sample #6). The Latin is never sped up. Job key: english_speed.


def combined(job):
    """Patrick, 31 Oct 14:04: "I love having all the audio on one file — English-Latin, Latin Latin. Do that as the
    standard now." Default ON for every drill and Bible job (a job can set "combined": false for the old two files)."""
    return not job.get('latin_only') and job.get('combined', True)


def latin_only_variant(job, slug_suffix='-latina'):
    """Patrick, 29 Oct 19:54: "for the Latin only version, ALWAYS double it so it's close in length to the English one.
    I like to hear it twice". Latin-only repeat = 2 x the main track's repeat."""
    rep = int(job.get('repeat', 3)) * 2
    t = re.sub(r'\s*\(×[^)]*\)\s*$', '', job['title'])
    return {**job, 'latin_only': True, 'repeat': rep, 'slug': job['slug'] + slug_suffix,
            'title': f'{t} · Latin only (× {rep})', 'summary': 'Latin only, twice as many rounds. ' + job.get('summary', '')}


# ---------------- speed samples (Patrick, 3 Nov 13:04: "speed up the English voice by 30% ... samples for both") ----------------
def run_speed_samples(job):
    """The same short ladder (English -> Latin, music bed, like a real track) with the ENGLISH at several speeds, in the free
    voices and in ElevenLabs (Iulia Flash). The Latin always stays at normal speed. Page: tests/<name>/index.html.
    Free: Piper's own speed (length_scale). ElevenLabs: its own speed (max 1.2), and +30% by stretching the normal clip."""
    import free_tts, html
    name = job.get('name', 'speed'); out_dir = f'tests/{name}'; os.makedirs(out_dir, exist_ok=True); os.makedirs('clips/free', exist_ok=True)
    pairs = job['pairs']; rows = []
    ven, vla = 'en_GB-jenny_dioco-medium', 'it_IT-paola-medium'
    def fclip(voice, text, ls=1.0):
        h = hashlib.sha1(f'{voice}|{text}' .encode() if ls == 1.0 else f'{voice}|{text}|ls{ls:.3f}'.encode()).hexdigest()[:16]
        w = f'clips/free/{h}.wav'
        if not os.path.exists(w):
            free_tts.say(voice, text, w, length_scale=ls)
        return audio.norm(audio.trim(audio.load(w), thr_db=-55, pad=0.12))
    V = json.load(open('pipeline/voices.json')); V = resolve_voices({'F': V['F']}); vid = V['F']; mdl = 'eleven_flash_v2_5'
    def eclip(text, speed=None):
        k = f'{vid}|{text}|0.5|{mdl}' + (f'|sp{speed}' if speed else '')
        p = f'clips/{hashlib.sha1(k.encode()).hexdigest()[:16]}.mp3'
        if not os.path.exists(p):
            el.tts(vid, text, p, stability=0.5, model=mdl, speed=speed); log('  rendered:', text[:50])
        return audio.norm(audio.trim(audio.load(p), thr_db=-55, pad=0.12))
    def track(en_clip, la_clip, key, label):
        seq = []
        for en, la in pairs:
            seq += [(en_clip(en), 0.45), (la_clip(la), 0.8)]
        voice, ev = audio.sequence(seq)
        x = audio.mix_music(voice, ev, MUSIC['v5'], -7, 7)
        f = f'{out_dir}/{key}.mp3'
        audio.save_mp3(x, f, {'title': label}, bitrate='96k', channels=1)
        rows.append((label, os.path.basename(f), f'{len(x) / audio.SR:.0f} s')); log('speed sample ok:', label)
    conv = lambda la: free_tts.latin_ipa(la, v_as_v=True)
    for v in job.get('variants', []):
        try:
            if v == 'free_100': track(lambda e: fclip(ven, e), lambda l: fclip(vla, conv(l)), 'free-100', 'FREE (Jenny + Paola) · English normal speed (now)')
            elif v == 'free_120': track(lambda e: fclip(ven, e, 1 / 1.2), lambda l: fclip(vla, conv(l)), 'free-120', 'FREE · English +20%')
            elif v == 'free_130': track(lambda e: fclip(ven, e, 1 / 1.3), lambda l: fclip(vla, conv(l)), 'free-130', 'FREE · English +30%')
            elif v == 'free_130s': track(lambda e: audio.tempo(fclip(ven, e), 1.3), lambda l: fclip(vla, conv(l)), 'free-130s', 'FREE · English +30% (sped up after, like #6)')
            elif v == 'free_150': track(lambda e: fclip(ven, e, 1 / 1.5), lambda l: fclip(vla, conv(l)), 'free-150', 'FREE · English +50% (the voice itself)')
            elif v == 'el_100': track(lambda e: eclip(e), lambda l: eclip(smart(l)), 'el-100', 'ELEVENLABS (Iulia) · English normal speed (now)')
            elif v == 'el_120': track(lambda e: eclip(e, 1.2), lambda l: eclip(smart(l)), 'el-120', 'ELEVENLABS · English +20% (its own top speed)')
            elif v == 'el_130': track(lambda e: audio.tempo(eclip(e), 1.3), lambda l: eclip(smart(l)), 'el-130', 'ELEVENLABS · English +30% (sped up after)')
        except Exception as e:
            log('variant failed:', v, e)
    items = ''.join(f'<li><b>{html.escape(l)}</b> <small>{d}</small><br><audio controls preload="none" src="{f}"></audio></li>' for l, f, d in rows)
    script = ''.join(f'<li>{html.escape(en)}<br><i>{html.escape(la)}</i></li>' for en, la in pairs)
    open(f'{out_dir}/index.html', 'w').write(
        '<!doctype html><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">'
        '<meta name="robots" content="noindex"><title>English speed</title>'
        '<style>body{font:16px/1.5 system-ui;max-width:560px;margin:24px auto;padding:0 16px;background:#1f3a38;color:#f4ecdc}'
        'li{margin:0 0 18px}audio{width:100%}small{opacity:.7}</style>'
        '<h1>English speed</h1><p>The opening of Ladder 18b, like a real track (music bed, normal pauses). Only the ENGLISH speed changes; the Latin is always normal speed.</p>'
        f'<ol>{items}</ol><h2>Script</h2><ol><small>{script}</small></ol>')
    if not rows:
        raise RuntimeError('No speed sample rendered.')
    return {'tests': len(rows), 'page': f'{BASE}/{out_dir}/'}


# ---------------- Ācta Diurna: the daily Latin news (Patrick, 7 Nov 2026) ----------------
def html_escape(t):
    import html
    return html.escape(str(t))


def run_news(job):
    """The daily Latin news show, FREE voices only (his order 7 Nov 21:28: "no eleven labs — only the free voices I love",
    20-30 min). lines = [kind, text]: 'en' = English headline (Jenny) · 'la' = Latin (Paola, IPA) · 'sec' = Latin section
    title (longer pause before) · 'p1' = Latin said only in pass 1 (e.g. "now again, Latin only").
    Pass 1 = everything; pass 2 = the Latin again (sec + la). Music v5 bed. Writes news/episodes/acta-<date>.mp3,
    news/episodes.json, then build_feed.py <BASE> news."""
    import free_tts
    ven, vla = job.get('voice_en', 'en_GB-jenny_dioco-medium'), job.get('voice_la', 'it_IT-paola-medium')
    os.makedirs('clips/free', exist_ok=True); os.makedirs('news/episodes', exist_ok=True)
    def fclip(voice, text):
        h = hashlib.sha1(f'{voice}|{text}'.encode()).hexdigest()[:16]
        w = f'clips/free/{h}.wav'
        if not os.path.exists(w):
            free_tts.say(voice, text, w)
        return audio.norm(audio.trim(audio.load(w), thr_db=-55, pad=0.12))
    conv = lambda la: free_tts.latin_ipa(la, v_as_v=True)
    # 26 Nov 2026 (his order: "make them all do german content from now on"): job "lang": "de" = the second language is GERMAN.
    # A German Piper voice reads the plain German text (no Latin IPA, no respelling). "speed_de" = Piper length_scale
    # (1.0 = normal, 1.15 = 15% slower). Same feed, same file names. Latin jobs (no "lang") are unchanged.
    if job.get('lang') == 'de':
        vla = job.get('voice_de', 'de_DE-thorsten-medium')
        ls = float(job.get('speed_de', 1.0))
        conv = lambda t: t
        def fclip(voice, text, _ls=ls, _vde=vla):
            k = f'{voice}|{text}' if (voice != _vde or _ls == 1.0) else f'{voice}|{text}|{_ls}'
            w = f'clips/free/{hashlib.sha1(k.encode()).hexdigest()[:16]}.wav'
            if not os.path.exists(w):
                free_tts.say(voice, text, w, length_scale=_ls if voice == _vde else 1.0)
            return audio.norm(audio.trim(audio.load(w), thr_db=-55, pad=0.12))
    sp = float(job.get('english_speed', ENGLISH_SPEED))
    # 9 Nov 2026 (his rule: "full English-Latin, then again but all Latin after"): 'pl' / 'spl' / 'p1pl' = [kind, English, Latin]:
    # pass 1 says the English then the Latin; pass 2 says the Latin only ('p1pl' only in pass 1). 'spl' = a section title.
    def build(lines, pass2):
        seq = []
        for ln in lines:
            kind = ln[0]
            if pass2 and kind in ('en', 'p1', 'p1pl'):
                continue
            if kind in ('sec', 'spl') and seq:
                seq[-1] = (seq[-1][0], max(seq[-1][1], 1.6))
            if kind == 'en':
                seq.append((audio.tempo(fclip(ven, ln[1]), sp), 0.6))
            elif kind in ('pl', 'spl', 'p1pl'):
                e, t = ln[1], ln[2]
                if not pass2:
                    seq.append((audio.tempo(fclip(ven, e), sp), job.get('pause_after_english', 0.45)))
                seq.append((fclip(vla, conv(t)), 1.0 if kind == 'spl' else job.get('pause_latin', 0.7)))
            else:
                t = ln[1]
                seq.append((fclip(vla, conv(t)), 1.0 if kind == 'sec' else job.get('pause_latin', 0.7)))
        return seq
    seq = build(job['lines'], False)
    seq[-1] = (seq[-1][0], 3.0)
    if job.get('second_pass', True):
        seq += build(job['lines'], True)
    voice, ev = audio.sequence(seq)
    x = audio.mix_music(voice, ev, MUSIC.get(job.get('music', 'v5')), job.get('music_level_db', -9), job.get('music_dip_db', 7))
    if job.get('test'):   # a sound test: tests/<test>/<name>.mp3 + index.html. NOT in the feed, NOT in episodes.json.
        od = f"tests/{job['test']}"; os.makedirs(od, exist_ok=True)
        tf = f"{job.get('name', 'sample')}.mp3"
        audio.save_mp3(x, f'{od}/{tf}', {'title': job.get('title', tf)}, bitrate='64k', channels=1)
        notes = {}
        if os.path.exists(f'{od}/notes.json'):
            notes = json.load(open(f'{od}/notes.json'))
        notes[tf] = job.get('title', tf)
        json.dump(notes, open(f'{od}/notes.json', 'w'), indent=1, ensure_ascii=False)
        rows = ''.join(f'<p><b>{html_escape(v)}</b><br><audio controls preload="none" src="{k}"></audio></p>' for k, v in sorted(notes.items()))
        open(f'{od}/index.html', 'w').write('<!doctype html><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">'
                                            f'<title>{html_escape(job["test"])}</title><body style="font-family:sans-serif;max-width:640px;margin:24px auto;padding:0 12px">'
                                            f'<h2>{html_escape(job.get("test_title", job["test"]))}</h2>{rows}</body>')
        log('built news test', f'{od}/{tf}', f'{len(x) / audio.SR / 60:.1f} min')
        return {'files': [f'{od}/{tf}'], 'minutes': round(len(x) / audio.SR / 60, 1)}
    fn = f"acta-{job['date']}{job.get('suffix', '')}.mp3"
    # a redo replaces every earlier file of the same day (new name so podcast apps fetch it again)
    old = [e for e in json.load(open('news/episodes.json')) if e['file'].startswith(f"acta-{job['date']}")]
    for e in old:
        if e['file'] != fn and os.path.exists('news/episodes/' + e['file']):
            os.remove('news/episodes/' + e['file'])
    eps = [e for e in json.load(open('news/episodes.json')) if e not in old]
    title = job['title']
    tags = {'title': title, 'artist': 'Ex Ōre Equī', 'album_artist': 'Ex Ōre Equī', 'album': 'Ex Ōre Equī',
            'genre': 'News', 'date': job['date'][:4]}
    audio.save_mp3(x, 'news/episodes/' + fn, tags, 'news/cover.jpg', bitrate='64k', channels=1)
    now = datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=11)))
    when = old[0]['date'] if old else now.isoformat(timespec='seconds')   # a redo keeps its day's place in the feed
    eps.append({'file': fn, 'title': title, 'date': when, 'summary': job.get('summary', '')})
    json.dump(eps, open('news/episodes.json', 'w'), indent=1, ensure_ascii=False)
    subprocess.run([sys.executable, 'build_feed.py', BASE, 'news'], check=True)
    log('built news', fn, f'{len(x) / audio.SR / 60:.1f} min')
    return {'files': [fn], 'minutes': round(len(x) / audio.SR / 60, 1)}


# ---------------- credits ----------------
def run_credits(job):
    """Log the ElevenLabs credits (logs/credits.json). Costs nothing."""
    s = el.subscription()
    for path, name in (('/models', 'models_read'), ('/sound-generation', None), ('/voices', 'voices_read')):
        if name:
            r = el.req('GET', path); s[name] = r.status_code
    r = el.req('GET', '/user'); s['user_read'] = r.status_code
    s['tier_note'] = 'checked permissions without spending credits'
    s['resets_sydney'] = datetime.datetime.fromtimestamp(s['resets'], datetime.timezone(datetime.timedelta(hours=11))).isoformat(timespec='minutes') if s.get('resets') else None
    s['at'] = datetime.datetime.now(datetime.timezone.utc).isoformat(timespec='seconds')
    os.makedirs('logs', exist_ok=True)
    json.dump(s, open('logs/credits.json', 'w'), indent=1)
    log('credits:', s)
    return {'credits': s}


# ---------------- drill (free voices, Piper; or ElevenLabs with engine: "eleven") ----------------
def run_drill(job):
    """A sentence ladder: each line English then Latin, each sentence shifts a little. Free (Piper), no credits.
    engine "eleven" (27 Oct): one ElevenLabs voice (job "voice": F or M from voices.json) says each line as its own whole
    clip (no cutting at all); Latin through smart spelling. Checks the credits first and stops before spending if the
    new clips would leave fewer than "keep_credits" (default 1000). The Latin-only track reuses the clips (free)."""
    if job.get('engine') == 'eleven':
        return run_drill_eleven(job)
    import free_tts
    ven, vla = job.get('voice_en', 'en_GB-jenny_dioco-medium'), job.get('voice_la', 'it_IT-paola-medium')
    os.makedirs('clips/free', exist_ok=True)
    def fclip(voice, text):
        h = hashlib.sha1(f'{voice}|{text}'.encode()).hexdigest()[:16]
        w = f'clips/free/{h}.wav'
        if not os.path.exists(w):
            free_tts.say(voice, text, w)
        return audio.norm(audio.trim(audio.load(w), thr_db=-55, pad=0.12))   # gentle trim: never touches speech
    items = []
    vv = job.get('v_as_v', True)   # v said as v: Patrick's pick (22 Oct, 9:27 pm)
    conv = (lambda la: free_tts.latin_ipa(la, v_as_v=vv)) if job.get('latin_ipa', True) else free_tts.latin_for_italian
    for en, la in job['pairs']:
        if job.get('latin_only'):
            items += [(fclip(vla, conv(la)), job.get('pause_latin_only', 0.6))]
        else:
            items += [(audio.tempo(fclip(ven, en), float(job.get('english_speed', ENGLISH_SPEED))), job.get('pause_after_english', 0.45)), (fclip(vla, conv(la)), job.get('pause_after_latin', 0.8))]
    n = int(job.get('repeat', 3)); seq = []
    for k in range(n):
        seq += items[:-1] + [(items[-1][0], 2.5)]
    if combined(job):   # 31 Oct standard: ONE file = English -> Latin, then the Latin alone twice
        lat = [(fclip(vla, conv(la)), job.get('pause_latin_only', 0.6)) for en, la in job['pairs']]
        seq[-1] = (seq[-1][0], 4.0)
        for k in range(2):
            seq += lat[:-1] + [(lat[-1][0], 3.0)]
    voice, ev = audio.sequence(seq)
    x = audio.mix_music(voice, ev, MUSIC.get(job.get('music', 'v5')), job.get('music_level_db', -7), job.get('music_dip_db', 7))
    eps = json.load(open('episodes.json'))
    fn = f"bonus-{job['slug']}.mp3"
    eps = [e for e in eps if e['file'] != fn]
    nxt = max([e['episode'] for e in eps] + [0]) + 1
    title = job['title']
    cover = audio.make_cover('cover.jpg', title, f"episodes/bonus-{job['slug']}-cover.jpg")
    now = datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=11)))
    tags = {'title': title, 'artist': 'Sermones Ambulātōriī', 'album_artist': 'Sermones Ambulātōriī',
            'album': 'Sermones Ambulātōriī · Season 1', 'track': str(nxt), 'genre': 'Language Learning', 'date': str(now.year)}
    audio.save_mp3(x, 'episodes/' + fn, tags, cover, bitrate='64k', channels=1)   # speech-friendly size (26 Oct)
    eps.append({'file': fn, 'title': title, 'season': 1, 'episode': nxt, 'date': now.isoformat(timespec='seconds'),
                'summary': job.get('summary', '')})
    json.dump(eps, open('episodes.json', 'w'), indent=1, ensure_ascii=False)
    subprocess.run([sys.executable, 'build_feed.py', BASE], check=True)
    log('built', fn, f'{len(x) / audio.SR / 60:.1f} min')
    files = [fn]
    if not job.get('latin_only') and not combined(job) and job.get('with_latin_only', True):   # old way (24 Oct): a separate Latin-only track
        files += run_drill(latin_only_variant(job))['files']
    return {'files': files}


def run_drill_eleven(job):
    V = json.load(open('pipeline/voices.json')); V.update(job.get('voices', {}))
    who = job.get('voice', 'F'); V = resolve_voices({who: V[who]}); vid = V[who]
    st = job.get('stability', 0.5); mdl = job.get('model')     # e.g. "eleven_flash_v2_5" = half price (27 Oct)
    def key(t): return f'clips/{hashlib.sha1(f"{vid}|{t}|{st}|{mdl or ""}".encode()).hexdigest()[:16]}.mp3'
    texts = []
    for en, la in job['pairs']:
        texts += ([] if job.get('latin_only') else [en]) + [smart(la)]
    new = {t for t in texts if not os.path.exists(key(t))}
    rate = 0.5 if mdl and ('flash' in mdl or 'turbo' in mdl) else 1.0
    cost = int(sum(len(t) for t in new) * rate)
    if new:
        cap = int(job.get('max_credits', 3000))
        log(f'eleven drill: {len(new)} new clips, about {cost} credits (model {mdl or "default"})')
        if cost > cap:
            raise RuntimeError(f'Too dear: about {cost} credits, cap {cap}. Nothing spent.')
        try:   # the key may lack the user_read permission (27 Oct): then the cap alone guards
            s = el.subscription(); keep = int(job.get('keep_credits', 1000)); log('credits left:', s['left'], 'of', s['limit'])
            if cost > s['left'] - keep:
                raise RuntimeError(f'Not enough credits: needs about {cost}, {s["left"]} left (keeping {keep}). Nothing spent.')
        except RuntimeError as e:
            if 'Not enough' in str(e): raise
            log('credits unknown (key cannot read them); going by the cap')
    def eclip(t):
        p = key(t)
        if not os.path.exists(p):
            os.makedirs('clips', exist_ok=True); el.tts(vid, t, p, stability=st, model=mdl); log('  rendered:', t[:60])
        return audio.norm(audio.trim(audio.load(p), thr_db=-55, pad=0.12))   # gentle trim: never touches speech
    items = []
    for en, la in job['pairs']:
        if job.get('latin_only'):
            items += [(eclip(smart(la)), job.get('pause_latin_only', 0.6))]
        else:
            # English +30% by default, sped up after (Patrick, 3 Nov 16:11: speed sample #6 "is good for eleven labs"); Latin unchanged
            items += [(audio.tempo(eclip(en), float(job.get('english_speed', ENGLISH_SPEED))), job.get('pause_after_english', 0.45)), (eclip(smart(la)), job.get('pause_after_latin', 0.8))]
    n = int(job.get('repeat', 2)); seq = []
    for k in range(n):
        seq += items[:-1] + [(items[-1][0], 2.5)]
    if combined(job):   # 30 Oct, standard from 31 Oct: ONE file = English -> Latin, then the Latin alone twice
        lat = [(eclip(smart(la)), job.get('pause_latin_only', 0.6)) for en, la in job['pairs']]
        seq[-1] = (seq[-1][0], 4.0)
        for k in range(2):
            seq += lat[:-1] + [(lat[-1][0], 3.0)]
    voice, ev = audio.sequence(seq)
    x = audio.mix_music(voice, ev, MUSIC.get(job.get('music', 'v5')), job.get('music_level_db', -7), job.get('music_dip_db', 7))
    eps = json.load(open('episodes.json'))
    fn = f"bonus-{job['slug']}.mp3"
    eps = [e for e in eps if e['file'] != fn]
    nxt = max([e['episode'] for e in eps] + [0]) + 1
    title = job['title']
    cover = audio.make_cover('cover.jpg', title, f"episodes/bonus-{job['slug']}-cover.jpg")
    now = datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=11)))
    tags = {'title': title, 'artist': 'Sermones Ambulātōriī', 'album_artist': 'Sermones Ambulātōriī',
            'album': 'Sermones Ambulātōriī · Season 1', 'track': str(nxt), 'genre': 'Language Learning', 'date': str(now.year)}
    audio.save_mp3(x, 'episodes/' + fn, tags, cover, bitrate='96k', channels=1)
    eps.append({'file': fn, 'title': title, 'season': 1, 'episode': nxt, 'date': now.isoformat(timespec='seconds'),
                'summary': job.get('summary', '')})
    json.dump(eps, open('episodes.json', 'w'), indent=1, ensure_ascii=False)
    subprocess.run([sys.executable, 'build_feed.py', BASE], check=True)
    log('built', fn, f'{len(x) / audio.SR / 60:.1f} min', f'(spent about {cost} credits)')
    files = [fn]
    if not job.get('latin_only') and not combined(job) and job.get('with_latin_only', True):
        files += run_drill_eleven(latin_only_variant(job))['files']
    return {'files': files}


# ---------------- grammar series (1 Nov 2026): English teaching + Latin pyramid, then the Latin alone twice ----------------
def run_grammar(job):
    """Patrick, 1 Nov: "a grammar intensive podcast ... English voice explanation of the grammar ... still utilises the
    pyramid ideas". lines: ["t", talk with {Latin} in braces] | ["p", English, Latin] | ["q", Latin, English] (ear quiz:
    Latin, pause, answer). One file: the lesson, then every p/q Latin line alone, twice (his one-file standard)."""
    V = json.load(open('pipeline/voices.json')); V.update(job.get('voices', {}))
    who = job.get('voice', 'F'); V = resolve_voices({who: V[who]}); vid = V[who]
    st = job.get('stability', 0.5); mdl = job.get('model')
    def key(t): return f'clips/{hashlib.sha1(f"{vid}|{t}|{st}|{mdl or ""}".encode()).hexdigest()[:16]}.mp3'
    def talk_parts(s):   # "Spot it: {cum}, then ..." -> [("en","Spot it:"),("la","cum"),("en",", then ...")]
        out = []
        for i, seg in enumerate(re.split(r'\{([^}]*)\}', s)):
            seg = seg.strip(' ')
            if seg.strip(' ,.;:'):
                out.append(('la' if i % 2 else 'en', seg))
        return out
    texts = []
    for ln in job['lines']:
        if ln[0] == 't': texts += [smart(x) if k == 'la' else x for k, x in talk_parts(ln[1])]
        elif ln[0] == 'p': texts += [ln[1], smart(ln[2])]
        elif ln[0] == 'q': texts += [smart(ln[1]), ln[2]]
    new = {t for t in texts if not os.path.exists(key(t))}
    rate = 0.5 if mdl and ('flash' in mdl or 'turbo' in mdl) else 1.0
    cost = int(sum(len(t) for t in new) * rate)
    if new:
        cap = int(job.get('max_credits', 3000))
        log(f'grammar: {len(new)} new clips, about {cost} credits (model {mdl or "default"})')
        if cost > cap:
            raise RuntimeError(f'Too dear: about {cost} credits, cap {cap}. Nothing spent.')
        try:
            s = el.subscription(); keep = int(job.get('keep_credits', 1000)); log('credits left:', s['left'], 'of', s['limit'])
            if cost > s['left'] - keep:
                raise RuntimeError(f'Not enough credits: needs about {cost}, {s["left"]} left (keeping {keep}). Nothing spent.')
        except RuntimeError as e:
            if 'Not enough' in str(e): raise
            log('credits unknown; going by the cap')
    def eclip(t):
        p = key(t)
        if not os.path.exists(p):
            os.makedirs('clips', exist_ok=True); el.tts(vid, t, p, stability=st, model=mdl); log('  rendered:', t[:60])
        return audio.norm(audio.trim(audio.load(p), thr_db=-55, pad=0.12))
    PE, PL, PT, PQ = job.get('pause_after_english', 0.45), job.get('pause_after_latin', 0.9), job.get('pause_after_talk', 0.7), job.get('quiz_think', 3.0)
    seq, lat = [], []
    fast = lambda c: audio.tempo(c, float(job.get('english_speed', ENGLISH_SPEED)))
    for ln in job['lines']:
        if ln[0] == 't':
            parts = talk_parts(ln[1])
            for i, (k, x) in enumerate(parts):
                last = i == len(parts) - 1
                seq.append((eclip(smart(x)) if k == 'la' else fast(eclip(x)), PT if last else 0.22))
        elif ln[0] == 'p':
            seq += [(fast(eclip(ln[1])), PE), (eclip(smart(ln[2])), PL)]
            lat.append(eclip(smart(ln[2])))
        elif ln[0] == 'q':
            seq += [(eclip(smart(ln[1])), PQ), (fast(eclip(ln[2])), 1.2)]
            lat.append(eclip(smart(ln[1])))
    seq[-1] = (seq[-1][0], 4.0)
    for k in range(2):
        seq += [(c, job.get('pause_latin_only', 0.7)) for c in lat[:-1]] + [(lat[-1], 3.0)]
    voice, ev = audio.sequence(seq)
    x = audio.mix_music(voice, ev, MUSIC.get(job.get('music', 'v5')), job.get('music_level_db', -7), job.get('music_dip_db', 7))
    fn = save_track(x, job['slug'], job['title'], job.get('summary', ''), bitrate='96k')
    log(f'(spent about {cost} credits)')
    return {'files': [fn]}


# ---------------- bible (free voices): verse by verse, English then Latin, + Latin only (28 Oct) ----------------
def save_track(x, slug, title, summary, bitrate='64k'):
    eps = json.load(open('episodes.json'))
    fn = f"bonus-{slug}.mp3"
    eps = [e for e in eps if e['file'] != fn]
    nxt = max([e['episode'] for e in eps] + [0]) + 1
    cover = audio.make_cover('cover.jpg', title, f"episodes/bonus-{slug}-cover.jpg")
    now = datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=11)))
    tags = {'title': title, 'artist': 'Sermones Ambulātōriī', 'album_artist': 'Sermones Ambulātōriī',
            'album': 'Sermones Ambulātōriī · Season 1', 'track': str(nxt), 'genre': 'Language Learning', 'date': str(now.year)}
    audio.save_mp3(x, 'episodes/' + fn, tags, cover, bitrate=bitrate, channels=1)
    eps.append({'file': fn, 'title': title, 'season': 1, 'episode': nxt, 'date': now.isoformat(timespec='seconds'), 'summary': summary})
    json.dump(eps, open('episodes.json', 'w'), indent=1, ensure_ascii=False)
    subprocess.run([sys.executable, 'build_feed.py', BASE], check=True)
    log('built', fn, f'{len(x) / audio.SR / 60:.1f} min')
    return fn


def save_show_track(x, show, slug, title, summary, bitrate, artist, genre='Religion', date=None):
    """A track for a separate show (its own folder + feed): <show>/episodes/<slug>.mp3, <show>/episodes.json, then
    build_feed.py <BASE> <show>. A re-render of the same slug replaces the old entry (and keeps its date)."""
    os.makedirs(f'{show}/episodes', exist_ok=True)
    eps = json.load(open(f'{show}/episodes.json')); fn = f'{slug}.mp3'
    old = [e for e in eps if e['file'] == fn]; eps = [e for e in eps if e['file'] != fn]
    now = datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=11)))
    tags = {'title': title, 'artist': artist, 'album_artist': artist, 'album': artist, 'track': str(len(eps) + 1),
            'genre': genre, 'date': str(now.year)}
    audio.save_mp3(x, f'{show}/episodes/' + fn, tags, f'{show}/cover.jpg', bitrate=bitrate, channels=1)
    eps.append({'file': fn, 'title': title, 'date': date or (old[0]['date'] if old else now.isoformat(timespec='seconds')), 'summary': summary})
    json.dump(eps, open(f'{show}/episodes.json', 'w'), indent=1, ensure_ascii=False)
    subprocess.run([sys.executable, 'build_feed.py', BASE, show], check=True)
    log('built', show, fn, f'{len(x) / audio.SR / 60:.1f} min')
    return fn


def run_voice_lab(job):
    """27 Dec 2026 ("The German woman voice is a bit fuzzy too ... any other free options"): free German voices side by side.
    samples = [{label, voice}], pairs = [[English, German]] (heard on the page), check = [German] (also said and read back
    by speech recognition: word errors), all free. Writes tests/<name>/ (page + mp3 + results.json). NOT in the feed."""
    import free_tts, difflib
    name = job['name']; od = f'tests/{name}'; os.makedirs(od, exist_ok=True); os.makedirs('clips/free', exist_ok=True)
    subprocess.run([sys.executable, '-m', 'pip', 'install', '-q', 'faster-whisper'], check=True)
    from faster_whisper import WhisperModel
    asr = WhisperModel(job.get('asr', 'small'), device='cpu', compute_type='int8')
    import numpy as np
    pcm16 = lambda w: np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', w, '-ac', '1', '-ar', '16000', '-f', 's16le', '-'],
                                    capture_output=True, check=True).stdout, '<i2').astype(np.float32) / 32768   # not through PyAV (version clash)
    W = lambda t: re.findall(r'[^\W_]+', t.lower())
    def raw(voice, text):
        w = f"clips/free/lab-{hashlib.sha1(f'{voice}|{text}'.encode()).hexdigest()[:16]}.wav"
        if not os.path.exists(w): free_tts.say(voice, text, w)
        return w
    clean = lambda w: audio.norm(audio.trim(audio.load(w), thr_db=-55, pad=0.12))
    rows, res = [], []
    for k, smp in enumerate(job['samples'], 1):
        try:
            seq = []
            for e, d in job['pairs']:
                seq += [(audio.tempo(clean(raw('en_GB-jenny_dioco-medium', e)), ENGLISH_SPEED), 0.45), (clean(raw(smp['voice'], d)), 0.8)]
            x = audio.sequence(seq, lead=0.3, tail=0.5)[0]; f = f's{k}.mp3'
            audio.save_mp3(x, f'{od}/{f}', {'title': smp['label']}, bitrate='96k', channels=1)
            bad, tot, miss, secs = 0, 0, [], 0.0
            for d in job['check']:
                w = raw(smp['voice'], d); secs += len(audio.load(w)) / audio.SR
                got = ' '.join(s.text for s in asr.transcribe(pcm16(w), language='de', beam_size=5)[0])
                a, b = W(d), W(got); ok = sum(m.size for m in difflib.SequenceMatcher(None, a, b, False).get_matching_blocks())
                bad += max(len(a), len(b)) - ok; tot += len(a)
                if a != b: miss.append([d, got.strip()])
            res.append({'file': f, **smp, 'word_errors': bad, 'words': tot, 'seconds': round(secs, 1), 'misread': miss}); rows.append((smp['label'], f))
            log('lab ok:', smp['label'], f'{bad}/{tot} word errors')
        except Exception as ex:
            log('lab failed:', smp['label'], repr(ex)[:400])
    json.dump(res, open(f'{od}/results.json', 'w'), indent=1, ensure_ascii=False)
    items = ''.join(f'<li><b>{html.escape(l)}</b><br><audio controls preload="none" src="{f}"></audio></li>' for l, f in rows)
    open(f'{od}/index.html', 'w').write('<!doctype html><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">'
        '<meta name="robots" content="noindex"><title>German voices</title><style>body{font:18px/1.5 system-ui;max-width:560px;margin:24px auto;padding:0 16px;background:#1f3a38;color:#f4ecdc}'
        'ol{padding-left:28px}li{margin:0 0 24px}audio{width:100%;margin-top:6px}</style><h1>German voices</h1>' f'<ol>{items}</ol>')
    if not rows: raise RuntimeError('No sample rendered.')
    return {'page': f'{BASE}/{od}/', 'samples': len(rows)}


def run_lesson(job):
    """27 Dec 2026 (his ask: "English to German useful sentences in the structure of a dialogue ... pyramids ... a short
    story after every set"): a GERMAN lesson with TWO German speakers, free voices. lines = ['en', English] (English only,
    pass 1) | ['t', English, German, who] (a title, longer pauses) | ['p', English, German, who] | ['p1t', ...] (a title
    said only in pass 1). who = a key of "voices_de". Pass 1 = English then German; pass 2 = all the German again, once.
    One file, main feed (save_track). Plain German text to the voice; the lean mixer (long tracks)."""
    import free_tts
    ven = job.get('voice_en', 'en_GB-jenny_dioco-medium'); V = job['voices_de']
    sp = float(job.get('english_speed', ENGLISH_SPEED)); ls = float(job.get('speed_de', 1.0))
    os.makedirs('clips/free', exist_ok=True)
    def fclip(voice, text, scale=1.0):
        k = f'{voice}|{text}' if scale == 1.0 else f'{voice}|{text}|{scale}'
        w = f'clips/free/{hashlib.sha1(k.encode()).hexdigest()[:16]}.wav'
        if not os.path.exists(w):
            free_tts.say(voice, text, w, length_scale=scale)
        return audio.norm(audio.trim(audio.load(w), thr_db=-55, pad=0.12))   # gentle trim: never touches speech
    def build(pass2):
        seq = []
        for ln in job['lines']:
            kind = ln[0]
            if pass2 and kind in ('en', 'p1t'):
                continue
            if kind != 'p' and seq:
                seq[-1] = (seq[-1][0], max(seq[-1][1], 1.8))
            if kind == 'en':
                seq.append((audio.tempo(fclip(ven, ln[1]), sp), 1.0)); continue
            _, e, t, who = ln
            if not pass2:
                seq.append((audio.tempo(fclip(ven, e), sp), job.get('pause_after_english', 0.45)))
            seq.append((fclip(V[who], t, ls), 1.2 if kind != 'p' else job.get('pause_german', 0.8 if not pass2 else 0.6)))
        return seq
    seq = build(False); seq[-1] = (seq[-1][0], 3.0); n1 = len(seq)
    if job.get('second_pass', True):
        seq += build(True)
    voice, ev = audio.sequence(seq); p1 = round(ev[n1 - 1][1] / 60, 1); del seq
    x = audio.mix_music_lean(voice, ev, MUSIC.get(job.get('music', 'v5')), job.get('music_level_db', -9), job.get('music_dip_db', 7))
    if job.get('replaces'):   # a redo under a new file name (podcast apps fetch it again): the old track leaves the feed and the site
        old = job['replaces']; eps = json.load(open('episodes.json'))
        json.dump([e for e in eps if e['file'] != old], open('episodes.json', 'w'), indent=1, ensure_ascii=False)
        for q in ('episodes/' + old, 'episodes/' + old[:-4] + '-cover.jpg'):
            if os.path.exists(q):
                os.remove(q)
    fn = save_track(x, job['slug'], job['title'], job.get('summary', ''))
    return {'files': [fn], 'minutes': round(len(x) / audio.SR / 60, 1), 'minutes_pass1': p1}


def run_bible(job):
    """Patrick, 28 Oct: "the Gospel of Matthew, English and Latin ... alternating verses ... and a Latin-only one ...
    whatever is equivalent to 15 minutes of Latin". Vulgate (Clementine) + Douay-Rheims (its English translation),
    free Piper voices (Jenny English, Paola Latin as IPA, v as v). Takes whole chapters; stops at the chapter end whose
    Latin-only time is closest to target_latin_min."""
    import free_tts
    ven, vla = job.get('voice_en', 'en_GB-jenny_dioco-medium'), job.get('voice_la', 'it_IT-paola-medium')
    os.makedirs('clips/free', exist_ok=True)
    eleven = job.get('engine') == 'eleven'   # 14 Nov 2026 (John 1-2, "Use ElevenLabs pls"): Iulia (Rossana) on Flash says both
    def norm_la(t):
        return t.replace('æ', 'ae').replace('Æ', 'Ae').replace('œ', 'oe').replace('Œ', 'Oe').replace('ë', 'e')
    if eleven:
        V = json.load(open('pipeline/voices.json')); V.update(job.get('voices', {}))
        who = job.get('voice', 'F'); vid = resolve_voices({who: V[who]})[who]
        st = job.get('stability', 0.5); mdl = job.get('model', 'eleven_flash_v2_5')
        def key(t): return f'clips/{hashlib.sha1(f"{vid}|{t}|{st}|{mdl or ""}".encode()).hexdigest()[:16]}.mp3'
        texts = [smart(norm_la(c['head_la'])) for c in job['chapters']] + [c['head_en'] for c in job['chapters']]
        for c in job['chapters']:
            texts += [v[0] for v in c['verses']] + [smart(norm_la(v[1])) for v in c['verses']]
        new = {t for t in texts if not os.path.exists(key(t))}
        cost = int(sum(len(t) for t in new) * (0.5 if mdl and ('flash' in mdl or 'turbo' in mdl) else 1.0))
        cap = int(job.get('max_credits', 3000))
        log(f'eleven bible: {len(new)} new clips, about {cost} credits (model {mdl})')
        if cost > cap:
            raise RuntimeError(f'Too dear: about {cost} credits, cap {cap}. Nothing spent.')
        try:
            sub = el.subscription(); keep = int(job.get('keep_credits', 1000)); log('credits left:', sub['left'], 'of', sub['limit'])
            if cost > sub['left'] - keep:
                raise RuntimeError(f'Not enough credits: needs about {cost}, {sub["left"]} left (keeping {keep}). Nothing spent.')
        except RuntimeError as e:
            if 'Not enough' in str(e): raise
            log('credits unknown; going by the cap')
        def fclip(voice, text):   # voice is ignored: one ElevenLabs voice for both languages
            p = key(text)
            if not os.path.exists(p):
                os.makedirs('clips', exist_ok=True); el.tts(vid, text, p, stability=st, model=mdl); log('  rendered:', text[:60])
            return audio.norm(audio.trim(audio.load(p), thr_db=-55, pad=0.12))   # gentle trim: never touches speech
        def la_text(t):
            return smart(norm_la(t))
    else:
        def fclip(voice, text):
            h = hashlib.sha1(f'{voice}|{text}'.encode()).hexdigest()[:16]
            w = f'clips/free/{h}.wav'
            if not os.path.exists(w):
                free_tts.say(voice, text, w)
            return audio.norm(audio.trim(audio.load(w), thr_db=-55, pad=0.12))
        def la_text(t):
            t = re.sub(r'j', 'i', re.sub(r'J', 'I', norm_la(t)))
            return free_tts.latin_ipa(t, v_as_v=True)
    PL, PE, PV, PH = job.get('pause_latin_only', 0.8), 0.5, 0.9, 1.6
    target = job.get('target_latin_min', 15 if job.get('show') != 'gospel' else 100000) * 60   # gospel: every chapter given
    chs, la_total, cum = [], 0.0, []
    for ch in job['chapters']:
        head_la = fclip(vla, la_text(ch['head_la']))
        vl = [fclip(vla, la_text(v[1])) for v in ch['verses']]
        secs = (len(head_la) + sum(len(c) for c in vl)) / audio.SR + PH + PL * len(vl)
        chs.append((ch, head_la, vl)); la_total += secs; cum.append(la_total)
        log(f"chapter {ch['n']}: Latin {secs / 60:.1f} min, total {la_total / 60:.1f}")
        if la_total >= target: break
    k = min(range(len(cum)), key=lambda i: abs(cum[i] - target)) + 1
    chs = chs[:k]; last = chs[-1][0]['n']
    span = f"{job['book_en']} {chs[0][0]['n']}" + (f"–{last}" if last != chs[0][0]['n'] else '')
    mus = lambda v, e: audio.mix_music(v, e, MUSIC.get(job.get('music', 'v5')), job.get('music_level_db', -7), job.get('music_dip_db', 7))
    save = save_track
    if job.get('show') == 'gospel':   # 14 Nov 2026: the separate feed "Verbum" (gospel/feed.xml)
        save = lambda x, slug, title, summary: save_show_track(x, 'gospel', slug, re.sub(r'^Bible · ', '', title), summary,
                                                                 '96k' if eleven else '64k', 'Verbum')
    elif eleven:
        save = lambda x, slug, title, summary: save_track(x, slug, title, summary, bitrate='96k')
    lat = []   # the Latin, twice through (his rule, 29 Oct)
    for rnd in range(2):
        for ch, head_la, vl in chs:
            lat += [(head_la, PH)] + [(c, PL) for c in vl]
        lat[-1] = (lat[-1][0], 3.0)
    efast = lambda c: audio.tempo(c, float(job.get('english_speed', ENGLISH_SPEED)))
    enla = []    # English then Latin, verse by verse
    for ch, head_la, vl in chs:
        enla += [(efast(fclip(ven, ch['head_en'])), PE), (head_la, PH)]
        for v, c in zip(ch['verses'], vl):
            enla += [(efast(fclip(ven, v[0])), PE), (c, PV)]
    if combined(job) and not job.get('only_latin'):   # 31 Oct standard: one file
        enla[-1] = (enla[-1][0], 4.0)
        voice, ev = audio.sequence(enla + lat)
        f = save(mus(voice, ev), job['slug'], f"Bible · {span} · English → Latin, then Latin × 2", job.get('summary', ''))
        return {'files': [f], 'chapters': k}
    voice, ev = audio.sequence(lat)
    f1 = save(mus(voice, ev), job['slug'] + job.get('latin_suffix', '-latina'), f"Bible · {span} · Latin only (× 2)", f"Latin only, twice through. {job.get('summary', '')}")
    if job.get('only_latin'):
        return {'files': [f1], 'chapters': k}
    voice, ev = audio.sequence(enla)
    f2 = save(mus(voice, ev), job['slug'], f"Bible · {span} · English → Latin", job.get('summary', ''))
    return {'files': [f2, f1], 'chapters': k}


# ---------------- episode ----------------
def resolve_voices(V):
    """Turn "name:Australian man" into a voice ID (exact, case-sensitive name in My Voices)."""
    if not any(str(v).startswith(('name:', 'shared:')) for v in V.values()):
        return {k: (v[3:] if str(v).startswith('id:') else v) for k, v in V.items()}
    mine = el.my_voices()
    out = {}
    for k, v in list(V.items()):
        if str(v).startswith('shared:'):          # e.g. "shared:italian:male" = best library voice, added once
            _, accent, gender = v.split(':')[:3]
            have = [m for m in mine if accent in ((m.get('labels') or {}).get('accent') or '').lower()
                    and ((m.get('labels') or {}).get('gender') or '') == gender and m.get('category') != 'cloned']
            if have:
                V[k] = 'id:' + have[0]['voice_id']; log('voice', k, '=', have[0]['name'], '(already in my voices)')
            else:
                pick = el.pick_shared(accent, gender)
                vid = el.add_shared(pick) if pick else None
                if not vid:
                    raise RuntimeError(f'Could not add a {accent} {gender} library voice (voice slots full?).')
                V[k] = 'id:' + vid; log('voice', k, '=', pick['name'], vid, '(added from the library)')
    for k, v in V.items():
        if str(v).startswith('id:'):
            out[k] = v[3:]; continue
        if str(v).startswith('name:'):
            hit = [m['voice_id'] for m in mine if m.get('name') == v[5:]] or \
                  [m['voice_id'] for m in mine if m.get('name', '').startswith(v[5:])][:1]
            if not hit:
                raise RuntimeError(f'Voice "{v[5:]}" not found. My voices: ' + ', '.join(m.get('name', '?') for m in mine))
            out[k] = hit[0]; log('voice', k, '=', v[5:], hit[0])
        else:
            out[k] = v
    return out


def run_episode(job):
    V = json.load(open('pipeline/voices.json'))
    V.update(job.get('voices', {}))
    V = resolve_voices(V)
    for k in {job.get('intro_by', 'F')} | {ln['who'] for ln in job['lines']}:
        if not V.get(k):
            raise RuntimeError(f'No voice set for speaker {k} (pipeline/voices.json or job "voices").')
    host = job.get('intro_by', 'F')
    pe, pl, plat = (job.get('pause_after_english', 0.35), job.get('pause_before_next', 0.55), job.get('pause_latin_only', 0.35))
    st = job.get('stability', 0.5)  # 0.5 = Natural: mild tags, no breathiness (19 Oct)
    q = job.get('quick', False)  # [quickly] made voices rush and gasp (19 Oct)
    intro = job.get('intro', [])  # [{en, la}], said by the host
    lines = job['lines']          # [{who: F|M, en, la}]

    def L(who, la):
        return clip(V[who], fast(smart(la), q), st)

    def E(who, en):
        return clip(V[who], fast(en, q), st)

    A, B = [], []
    if job.get('mode') == 'dialogue':   # the Episode 1 recipe: whole conversation in one go, cut softly
        pe, pl = job.get('pause_after_english', 0.5), job.get('pause_before_next', 0.8)
        st = job.get('stability', 0.2)
        IN = dialogue_clips([x for it in intro for x in ((V[host], it['en']), (V[host], smart(it['la'])))], st) if intro else []
        EN = dialogue_clips([(V[ln['who']], ln['en']) for ln in lines], st)
        LA = dialogue_clips([(V[ln['who']], smart(ln['la'])) for ln in lines], st)
        for i in range(len(intro)):
            A += [(IN[2 * i], pe), (IN[2 * i + 1], pl * (1.5 if i == len(intro) - 1 else 1))]
            B += [(IN[2 * i + 1], pl)]
        for i in range(len(lines)):
            A += [(EN[i], pe), (LA[i], pl)]
            B += [(LA[i], plat)]
        intro, lines_iter = [], []
    else:
        lines_iter = lines
    for i, it in enumerate(intro):
        A += [(E(host, it['en']), pe), (L(host, it['la']), pl * (1.4 if i == len(intro) - 1 else 1))]
        B += [(L(host, it['la']), pl)]
    for i, ln in enumerate(lines_iter):
        # same speaker goes on (a long turn, thinking for a word): a shorter gap; a line can set its own "gap"
        same = i + 1 < len(lines_iter) and lines_iter[i + 1]['who'] == ln['who']
        g = ln.get('gap', pl * 0.6 if same else pl)
        A += [(E(ln['who'], ln['en']), pe), (L(ln['who'], ln['la']), g)]
        B += [(L(ln['who'], ln['la']), ln.get('gap', plat * 0.7 if same else plat))]
    def rep(items, n):
        out = []
        for k in range(n):
            out += items[:-1] + [(items[-1][0], 2.5)]
        return out

    n3 = int(job.get('repeat', 3))      # every track = the whole dialogue, 3 times
    tracks = [('a', rep(A, n3), f'English → Latin × {n3}', f' Each line in English, then in Latin. The whole dialogue {n3} times.'),
              ('b', rep(B, n3), f'Latin only × {n3}', f' Latin only. The whole dialogue {n3} times.')]
    if job.get('latin_loop'):           # optional extra long Latin loop
        k = int(job['latin_loop'])
        tracks.append(('c', rep(B, k), f'Latin only × {k}', f' Latin only, {k} times in a row (a long loop).'))

    music = MUSIC.get(job.get('music', 'v5'), MUSIC['v5'])
    lvl, dip = job.get('music_level_db', -7), job.get('music_dip_db', 7)
    num = int(job['number']); season = int(job.get('season', 1)); slug = job['slug']; title = job['title']
    eps = json.load(open('episodes.json'))
    pre = f's{season}e{num:02d}'
    for e in [e for e in eps if e['file'].startswith(pre)]:   # a remake replaces the old version
        if os.path.exists('episodes/' + e['file']):
            os.remove('episodes/' + e['file'])
    eps = [e for e in eps if not e['file'].startswith(pre)]
    nxt = max([e['episode'] for e in eps] + [0]) + 1
    cover = audio.make_cover('cover.jpg', title, f'episodes/s{season}e{num:02d}-cover.jpg')
    now = datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=11)))
    made = []
    for code, items, label, extra in tracks:
        summ = job.get('summary', '') + extra
        voice, ev = audio.sequence(items)
        x = audio.mix_music(voice, ev, music, lvl, dip)
        fn = f's{season}e{num:02d}{code}-{slug}.mp3'
        tags = {'title': f'Chat · {title} · {label}', 'artist': 'Sermones Ambulātōriī', 'album_artist': 'Sermones Ambulātōriī',
                'album': f'Sermones Ambulātōriī · Season {season}', 'track': str(nxt), 'genre': 'Language Learning', 'date': str(now.year)}
        audio.save_mp3(x, 'episodes/' + fn, tags, cover)
        eps = [e for e in eps if e['file'] != fn]
        eps.append({'file': fn, 'title': tags['title'], 'season': season, 'episode': nxt,
                    'date': (now + datetime.timedelta(minutes=len(made))).isoformat(timespec='seconds'), 'summary': summ.strip()})
        made.append(fn); nxt += 1
        log('built', fn, f'{len(x) / audio.SR / 60:.1f} min')
    json.dump(eps, open('episodes.json', 'w'), indent=1, ensure_ascii=False)
    subprocess.run([sys.executable, 'build_feed.py', BASE], check=True)
    return {'files': made}


any_migrate = [False]


def run_redo_latin(job):
    """Remake the Latin-only tracks of earlier jobs with the doubled repeat (29 Oct). Clips are cached: 0 credits."""
    files = []
    for jp in job['jobs']:
        j = json.load(open(jp))
        old = 'bonus-' + j['slug'] + '-latina.mp3'
        eps = [e for e in json.load(open('episodes.json')) if e['file'] != old]
        json.dump(eps, open('episodes.json', 'w'), indent=1, ensure_ascii=False)
        for f in ('episodes/' + old, 'episodes/' + old.replace('.mp3', '-cover.jpg')):
            if os.path.exists(f): os.remove(f)
        if j['type'] == 'bible':
            files += run_bible({**j, 'only_latin': True, 'latin_suffix': '-latina-x2'})['files']
        elif j.get('engine') == 'eleven':
            files += run_drill_eleven(latin_only_variant(j, '-latina-x2'))['files']
        else:
            files += run_drill(latin_only_variant(j, '-latina-x2'))['files']
    subprocess.run([sys.executable, 'build_feed.py', BASE], check=True)
    return {'files': files}


def run_merge(job):
    """31 Oct (Patrick: "republish and combine all the old episodes so that their English-Latin, and Latin only parts are
    combined ... clean up my feed"): join each English -> Latin track and its Latin-only track into ONE file (no new
    audio, 0 credits), keep the original date, remove the old entries and files. Items: {a, b, slug, title, bitrate}.
    "drop": files to remove from the feed without a replacement."""
    eps = json.load(open('episodes.json')); by = {e['file']: e for e in eps}; made = []
    for it in job['items']:
        a, b = 'episodes/' + it['a'], 'episodes/' + it['b']
        if it['a'] not in by or it['b'] not in by or not os.path.exists(a) or not os.path.exists(b):
            log('merge skipped (missing):', it['a'], it['b']); continue
        fn = f"bonus-{it['slug']}.mp3"; out = 'episodes/' + fn
        cover = audio.make_cover('cover.jpg', it['title'], f"episodes/bonus-{it['slug']}-cover.jpg")
        subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', a, '-i', b, '-i', cover,
                        '-filter_complex', '[0:a]aresample=44100,aformat=channel_layouts=mono[x];[1:a]aresample=44100,aformat=channel_layouts=mono[y];[x][y]concat=n=2:v=0:a=1[o]',
                        '-map', '[o]', '-map', '2:v', '-c:a', 'libmp3lame', '-b:a', it.get('bitrate', '64k'), '-ac', '1',
                        '-c:v', 'mjpeg', '-disposition:v', 'attached_pic', '-id3v2_version', '3',
                        '-metadata', f"title={it['title']}", '-metadata', 'artist=Sermones Ambulātōriī',
                        '-metadata', 'album=Sermones Ambulātōriī · Season 1', out], check=True)
        old = by[it['a']]
        new = {'file': fn, 'title': it['title'], 'season': 1, 'episode': old.get('episode'), 'date': old.get('date'),
               'summary': it.get('summary') or old.get('summary', ''), 'host': 'pages'}
        eps = [e for e in eps if e['file'] not in (it['a'], it['b'])] + [new]
        for f in (it['a'], it['b']):
            for q in ('episodes/' + f, 'episodes/' + f.replace('.mp3', '-cover.jpg')):
                if os.path.exists(q): os.remove(q)
        made.append(fn); log('merged', it['a'], '+', it['b'], '->', fn)
    for f in job.get('drop', []):
        eps = [e for e in eps if e['file'] != f]
        for q in ('episodes/' + f, 'episodes/' + f.replace('.mp3', '-cover.jpg')):
            if os.path.exists(q): os.remove(q)
        log('dropped', f)
    eps.sort(key=lambda e: e.get('date') or '')
    json.dump(eps, open('episodes.json', 'w'), indent=1, ensure_ascii=False)
    import publish
    publish.keep_in_site(log)
    return {'files': made}


def run_kids(job):
    """Kids show "Leō Parvus" (31 Oct). Job "voices": {role: "name:<my voice>" | {"design": description, "name": name}}
    (designed voices are made once and kept in pipeline/voices-kids.json). Items: {who, en?, la, gap?, gus?} lines (en =
    said first, then the Latin by the same voice; gus = a pause after it for the child to copy), {sfx: key} (job "sfx":
    {key: [prompt, seconds]}), {song: true} (job "song": {prompt, ms, chant, chant_by}). Job "ambience": [prompt, seconds]."""
    kv_path = 'pipeline/voices-kids.json'
    KV = json.load(open(kv_path)) if os.path.exists(kv_path) else {}
    mine = el.my_voices(); V = {}
    sample = job.get('design_sample', 'Hello! I am here in the kitchen. Milk, please! Water, please! Thank you very much. Salvē! Lac, quaesō! Grātiās!')
    for role, spec in job['voices'].items():
        if isinstance(spec, str):
            V[role] = resolve_voices({'x': spec})['x']; continue
        nm = spec['name']
        hit = [m['voice_id'] for m in mine if m.get('name') == nm]
        if hit:
            V[role] = hit[0]; continue
        vid = el.design_voice(nm, spec['design'], sample)
        if not vid:
            fb = spec.get('fallback', 'name:Rossana'); V[role] = resolve_voices({'x': fb})['x']; log('kids voice', role, 'design failed, fallback', fb)
        else:
            V[role] = vid; KV[nm] = vid; log('kids voice', role, 'designed:', nm, vid)
    json.dump(KV, open(kv_path, 'w'), indent=1, ensure_ascii=False)
    st = job.get('stability', 0.45); os.makedirs('clips', exist_ok=True)
    def say(who, t):
        pth = f'clips/k-{hashlib.sha1(f"{V[who]}|{t}|{st}".encode()).hexdigest()[:16]}.mp3'
        if not os.path.exists(pth): el.tts(V[who], t, pth, stability=st)
        return audio.norm(audio.trim(audio.load(pth), thr_db=-55, pad=0.12))
    def sfx(key):
        prompt, secs = job['sfx'][key]
        pth = f'clips/sfx-{hashlib.sha1(f"{prompt}|{secs}".encode()).hexdigest()[:16]}.mp3'
        if not os.path.exists(pth) and not el.sound_effect(prompt, pth, secs):
            return None
        return audio.norm(audio.load(pth)) * job.get('sfx_gain', 0.5)
    sg = job['song']; sp = f'clips/song-{hashlib.sha1(sg["prompt"].encode()).hexdigest()[:16]}.mp3'
    if os.path.exists(sp) or el.music(sg['prompt'], sp, sg.get('ms', 30000)):
        song = audio.norm(audio.load(sp)) * 0.8; log('song: sung by Eleven Music')
    else:
        parts = []
        for ln in sg['chant']:
            parts += [say(sg.get('chant_by', 'P'), smart(ln)), audio.sil(0.35)]
        song = audio.np.concatenate(parts); log('song: chanted (music refused)')
    seq = []
    for it in job['items']:
        if 'sfx' in it:
            x = sfx(it['sfx'])
            if x is not None: seq.append((x, it.get('gap', 0.3)))
        elif it.get('song'):
            seq.append((song, 1.0))
        else:
            if it.get('en'):
                seq.append((say(it['who'], it['en']), job.get('pause_after_english', 0.45)))
            seq.append((say(it['who'], smart(it['la'])), (job.get('gus_pause', 2.8) if it.get('gus') else it.get('gap', 0.9))))
    voice, ev = audio.sequence(seq, lead=0.8, tail=2.0)
    x = audio.mix_music(voice, ev, MUSIC.get(job.get('music', 'v5')), job.get('music_level_db', -14), job.get('music_dip_db', 8))
    if job.get('ambience'):
        prompt, secs = job['ambience']
        ap = f'clips/amb-{hashlib.sha1(f"{prompt}|{secs}".encode()).hexdigest()[:16]}.mp3'
        if os.path.exists(ap) or el.sound_effect(prompt, ap, secs):
            amb = audio.norm(audio.load(ap)); reps = int(len(x) / len(amb)) + 1
            fade = int(0.5 * audio.SR); w = audio.np.ones(len(amb)); w[:fade] = audio.np.linspace(0, 1, fade); w[-fade:] = audio.np.linspace(1, 0, fade)
            x = x + audio.np.tile(amb * w, reps)[:len(x)] * (10 ** (job.get('ambience_db', -26) / 20)); log('ambience added')
    f = save_track(x, job['slug'], job['title'], job.get('summary', ''), bitrate='96k')
    eps = json.load(open('episodes.json'))   # drop older episodes he asked to remove
    for old in job.get('drop', []):
        eps = [e for e in eps if e['file'] != old]
        for q in ('episodes/' + old, 'episodes/' + old.replace('.mp3', '-cover.jpg')):
            if os.path.exists(q): os.remove(q)
    json.dump(eps, open('episodes.json', 'w'), indent=1, ensure_ascii=False)
    subprocess.run([sys.executable, 'build_feed.py', BASE], check=True)
    return {'files': [f], 'voices': {k: v for k, v in V.items()}}


# ---------------- book (16 Nov 2026): the graded reader "Vir Rōmānus" as a full-cast audiobook ----------------
def run_book(job):
    """Patrick, 16 Nov 2026: "The new Vir Romanus — could you create an audio podcast for that ... Use eleven labs. You
    decide voices ... Latin English interleaved; Latin Latin." One chapter per job, own feed (show "vir").
    job: voices {role: "name:<my voice>" | {"design": text, "name": name, "sample": text, "fallback": "name:..."}},
    cast {speaker: role}, items [{who, en?, la?, kind: head|line|word|en_only|sfx, sfx?}], sfx {key: [prompt, secs]}.
    One file: every item English then Latin (same voice), then the Latin alone twice (heads, lines, sfx; no word list).
    Clips: clips/book/ (re-encoded 48k mono to keep the site small), all rendered first, 4 at a time."""
    import concurrent.futures as cf
    vb_path = 'pipeline/voices-book.json'
    VB = json.load(open(vb_path)) if os.path.exists(vb_path) else {}
    mine = el.my_voices(); V = {}
    for role, spec in job['voices'].items():
        if isinstance(spec, str):
            V[role] = resolve_voices({'x': spec})['x']; continue
        nm = spec['name']
        hit = [m['voice_id'] for m in mine if m.get('name') == nm] or ([VB[nm]] if VB.get(nm) else [])
        if hit:
            V[role] = hit[0]; continue
        vid = el.design_voice(nm, spec['design'], spec['sample'])
        if vid:
            V[role] = vid; VB[nm] = vid; log('book voice', role, 'designed:', nm, vid)
            mine.append({'name': nm, 'voice_id': vid})
        else:
            fb = spec.get('fallback', 'name:Rossana'); V[role] = resolve_voices({'x': fb})['x']; log('book voice', role, 'design failed, fallback', fb)
    json.dump(VB, open(vb_path, 'w'), indent=1, ensure_ascii=False)
    cast = job['cast']; st = job.get('stability', 0.5); mdl = job.get('model', 'eleven_flash_v2_5')
    def vid_of(who): return V[cast.get(who, who if who in V else 'N')]
    def key(v, t): return f'clips/book/{hashlib.sha1(f"{v}|{t}|{st}|{mdl}".encode()).hexdigest()[:16]}.mp3'
    jobs = []
    for it in job['items']:
        if it['kind'] == 'sfx': continue
        v = vid_of(it['who'])
        if it.get('en'): jobs.append((v, it['en']))
        if it.get('la'): jobs.append((v, smart(it['la'])))
    jobs = list(dict.fromkeys(jobs)); new = [(v, t) for v, t in jobs if not os.path.exists(key(v, t))]
    cost = int(sum(len(t) for v, t in new) * (0.5 if ('flash' in mdl or 'turbo' in mdl) else 1.0))
    cap = int(job.get('max_credits', 12000))
    log(f'book: {len(jobs)} clips, {len(new)} new, about {cost} credits (model {mdl})')
    if cost > cap:
        raise RuntimeError(f'Too dear: about {cost} credits, cap {cap}. Nothing spent.')
    try:
        sub = el.subscription(); keep = int(job.get('keep_credits', 1000)); log('credits left:', sub['left'], 'of', sub['limit'])
        if cost > sub['left'] - keep:
            raise RuntimeError(f'Not enough credits: needs about {cost}, {sub["left"]} left (keeping {keep}). Nothing spent.')
    except RuntimeError as e:
        if 'Not enough' in str(e): raise
        log('credits unknown; going by the cap')
    os.makedirs('clips/book', exist_ok=True)
    def render(vt):
        v, t = vt; p = key(v, t); tmp = p + '.raw.mp3'
        el.tts(v, t, tmp, stability=st, model=mdl)
        subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', tmp, '-ac', '1', '-b:a', '48k', p], check=True); os.remove(tmp)
    with cf.ThreadPoolExecutor(max_workers=int(job.get('threads', 4))) as ex:
        for k, _ in enumerate(ex.map(render, new)):
            if k % 50 == 0: log(f'  rendered {k + 1}/{len(new)}')
    def c(who, t): return audio.norm(audio.trim(audio.load(key(vid_of(who), t)), thr_db=-55, pad=0.12))   # gentle trim: never touches speech
    sfx = {}
    for k, (prompt, secs) in job.get('sfx', {}).items():
        pth = f'clips/book/sfx-{hashlib.sha1(f"{prompt}|{secs}".encode()).hexdigest()[:16]}.mp3'
        if os.path.exists(pth) or el.sound_effect(prompt, pth, secs):
            sfx[k] = audio.norm(audio.load(pth)) * job.get('sfx_gain', 0.6)
    efast = lambda x: audio.tempo(x, float(job.get('english_speed', ENGLISH_SPEED)))
    G = {'head': (0.5, 1.1), 'line': (0.45, 0.8), 'word': (0.35, 0.7)}
    enla, lat = [], []
    for i, it in enumerate(job['items']):
        k = it['kind']
        if k == 'sfx':
            if it['sfx'] in sfx: enla.append((sfx[it['sfx']], 0.6)); lat.append((sfx[it['sfx']], 0.5))
            continue
        if k == 'en_only':
            enla.append((efast(c(it['who'], it['en'])), 1.0)); continue
        nxt = job['items'][i + 1]['kind'] if i + 1 < len(job['items']) else ''
        pe, pl = G.get(k, G['line'])
        if nxt == 'head': pl += 0.8
        if it.get('en'): enla.append((efast(c(it['who'], it['en'])), pe))
        if it.get('la'):
            x = c(it['who'], smart(it['la'])); enla.append((x, pl))
            if k != 'word': lat.append((x, (1.4 if nxt == 'head' else 0.0) + (0.9 if k == 'head' else job.get('pause_latin_only', 0.6))))
    enla[-1] = (enla[-1][0], 4.0); lat[-1] = (lat[-1][0], 3.0)
    # "latin_only": true (Patrick 16 Nov 20:11: "one mega episode that is JUST LATIN 1x all tracks all together") = the Latin pass once.
    seq = lat if job.get('latin_only') else enla + lat + lat
    voice, ev = audio.sequence(seq); del enla, lat, seq
    x = audio.mix_music_lean(voice, ev, MUSIC.get(job.get('music', 'v5')), job.get('music_level_db', -7), job.get('music_dip_db', 7))
    f = save_show_track(x, job.get('show', 'vir'), job['slug'], job['title'], job.get('summary', ''), job.get('bitrate', '64k'),
                        'Vir Rōmānus', genre='Language Learning', date=job.get('date'))
    return {'files': [f], 'minutes': round(len(x) / audio.SR / 60, 1), 'credits': cost, 'voices': V}


def run_to_pages(job):
    import publish
    return {'brought_back': publish.bring_back(log)}


def run_migrate(job):
    any_migrate[0] = True      # publish step shrinks the free tracks and moves every MP3 to the release
    return {'migrate': True}


def main():
    done_any = False
    for jp in sorted(glob.glob('jobs/*.json')):
        if jp.endswith('.done.json') or os.path.exists(jp[:-5] + '.done.json'):
            continue
        job = json.load(open(jp)); el.LOG.clear()
        nb = job.get('not_before')   # e.g. "2026-10-28": hold the job until that Sydney date (experiment 152)
        if nb and datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=11))).date().isoformat() < nb:
            print('held until', nb, ':', jp); continue
        log('== job', jp, job.get('type'))
        res = {'job': jp, 'ok': False}
        try:
            res.update({'audition': run_audition, 'test': run_test, 'drill': run_drill, 'migrate': run_migrate, 'credits': run_credits, 'to_pages': run_to_pages, 'voice_samples': run_voice_samples, 'bible': run_bible, 'redo_latin': run_redo_latin, 'merge': run_merge, 'kids': run_kids, 'grammar': run_grammar, 'speed_samples': run_speed_samples, 'news': run_news, 'book': run_book, 'lesson': run_lesson, 'voice_lab': run_voice_lab}.get(job['type'], run_episode)(job)); res['ok'] = True
        except Exception as e:
            res['error'] = repr(e); log(traceback.format_exc())
        res['log'] = el.LOG[-200:]
        res['at'] = datetime.datetime.now(datetime.timezone.utc).isoformat(timespec='seconds')
        if res['ok']:
            json.dump(res, open(jp[:-5] + '.done.json', 'w'), indent=1, ensure_ascii=False)
        os.makedirs('logs', exist_ok=True)
        json.dump(res, open('logs/last-run.json', 'w'), indent=1, ensure_ascii=False)
        done_any = True
    if not done_any:
        print('no new jobs')
    import publish
    try:
        publish.publish_all(log=log, shrink_free=any_migrate[0])
    except Exception as e:
        log('publish failed (files stay in the site):', repr(e))


if __name__ == '__main__':
    main()
