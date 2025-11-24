
from sentence_transformers import SentenceTransformer
import numpy as np
from sklearn.metrics.pairwise import cosine_similarity
from utils import clean_text, word_count, sentence_count, count_fillers

MODEL_NAME = "all-MiniLM-L6-v2"
_model = None

def _get_model():
    global _model
    if _model is None:
        _model = SentenceTransformer(MODEL_NAME)
    return _model

def embed_texts(texts):
    model = _get_model()
    return model.encode(texts, convert_to_numpy=True, show_progress_bar=False)

def semantic_similarity(a_embed, b_embed):
    if a_embed.ndim == 1:
        a = a_embed.reshape(1, -1)
    else:
        a = a_embed
    if b_embed.ndim == 1:
        b = b_embed.reshape(1, -1)
    else:
        b = b_embed
    sim = cosine_similarity(a, b)
    return float(np.max(sim))

def score_criterion(transcript, criterion, alpha=0.6, beta=0.4):
    txt = clean_text(transcript)
    wc, words = word_count(txt)
    filler = count_fillers(txt)
    _, sents = sentence_count(txt)

    keyword_hits = []
    for kw in criterion.get('keywords', []):
        if kw and kw.lower() in txt.lower():
            keyword_hits.append(kw)
    keyword_ratio = 0.0
    if criterion.get('keywords'):
        keyword_ratio = len(keyword_hits) / max(1, len(criterion.get('keywords')))

    minw = criterion.get('min_words')
    maxw = criterion.get('max_words')
    length_score = 1.0
    if minw is not None or maxw is not None:
        if minw and wc < minw:
            length_score = wc / (minw + 1.0)
        if maxw and wc > maxw:
            length_score = max(0.0, 1 - (wc - maxw) / (maxw + 10.0))

    filler_penalty = max(0.0, 1.0 - (filler * 0.05))
    rule_score = (0.5 * keyword_ratio + 0.3 * length_score + 0.2 * filler_penalty)

    emb_trans = embed_texts([txt])[0]
    desc = criterion.get('description') or ""
    emb_desc = embed_texts([desc])[0]
    sem_sim = semantic_similarity(emb_trans, emb_desc)
    sem_score = float(sem_sim)

    combined = alpha * rule_score + beta * sem_score
    criterion_weight = float(criterion.get('weight', 1.0))
    score = combined * criterion_weight

    details = {
        'criterion': criterion.get('id'),
        'word_count': wc,
        'filler_count': filler,
        'keywords_expected': criterion.get('keywords', []),
        'keywords_found': keyword_hits,
        'keyword_ratio': keyword_ratio,
        'length_score': length_score,
        'rule_score': round(rule_score, 4),
        'semantic_similarity': round(sem_score, 4),
        'combined_normalized': round(combined, 4),
        'criterion_weight': criterion_weight,
        'score_raw': round(score, 4)
    }
    return score, details

def score_all(transcript, criteria, alpha=0.6, beta=0.4):
    per_crit = []
    total_weight = sum(c.get('weight', 0.0) for c in criteria)
    if total_weight == 0:
        total_weight = 1.0
    total_raw = 0.0
    for c in criteria:
        sc, details = score_criterion(transcript, c, alpha=alpha, beta=beta)
        per_crit.append(details)
        total_raw += sc

    normalized = (total_raw / total_weight) * 100.0
    normalized = max(0.0, min(100.0, normalized))
    return {
        'overall_score': round(normalized, 2),
        'per_criterion': per_crit,
        'total_raw': round(total_raw, 4),
        'total_weight': total_weight
    }
