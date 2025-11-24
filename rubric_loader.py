
import pandas as pd

def load_rubric(path):
    df = pd.read_excel(path)
    df = df.fillna("")
    expected = ['Criterion','Description','Keywords','Weight']
    for c in expected:
        if c not in df.columns:
            raise ValueError(f"Rubric missing required column: {c}")
    criteria = []
    for _, r in df.iterrows():
        keywords = [k.strip().lower() for k in str(r.get('Keywords','')).split(',') if k.strip()]
        criteria.append({
            'id': r['Criterion'],
            'description': str(r['Description']),
            'keywords': keywords,
            'weight': float(r['Weight']) if r['Weight']!="" else 0.0,
            'min_words': int(r['MinWords']) if 'MinWords' in df.columns and r.get('MinWords') not in (None,"") else None,
            'max_words': int(r['MaxWords']) if 'MaxWords' in df.columns and r.get('MaxWords') not in (None,"") else None
        })
    return criteria
