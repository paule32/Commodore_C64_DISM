"""757: local distributional word embeddings from training text (NumPy).
Small hashed context projection; no downloaded model and no dense V x V matrix.
"""
import hashlib
import numpy as np
from collections import Counter
from agent_0002_semantic import profile
DIM = 48

def _context(word):
    digest = hashlib.sha256(word.encode()).digest()
    v = np.zeros(DIM)
    for i in range(0,32,2):
        v[digest[i]%DIM] += 1 if digest[i+1]&1 else -1
    return v

def train_embeddings(texts):
    # Local corpus, bounded memory. Rare words outside the cap are OOV.
    corpus = [profile(t).terms for t in texts]
    counts = Counter(w for words in corpus for w in words)
    vocab = sorted(counts, key=lambda w:(-counts[w],w))[:4096]
    index = {w:i for i,w in enumerate(vocab)}
    vectors = np.zeros((len(vocab),DIM))
    cache = {w:_context(w) for w in vocab}
    for words in corpus:
        for i,w in enumerate(words):
            if w not in index: continue
            for j in range(max(0,i-2),min(len(words),i+3)):
                c = words[j]
                if j!=i and c in cache:
                    vectors[index[w]] += cache[c]/(abs(j-i)*counts[c]**.5)
    lengths=np.linalg.norm(vectors,axis=1,keepdims=True)
    vectors /= np.maximum(lengths,1e-12)
    return vocab,vectors

class Embeddings:
    def __init__(self,vocab=(),vectors=None):
        self.index={w:i for i,w in enumerate(vocab)}
        self.vectors=np.zeros((0,DIM)) if vectors is None else vectors
    def sentence(self,terms):
        rows=[self.vectors[self.index[w]] for w in terms if w in self.index]
        if not rows:return np.zeros(DIM)
        v=np.mean(rows,axis=0);return v/max(float(np.linalg.norm(v)),1e-12)
    def similarity(self,a,b):
        return float(np.clip(np.dot(self.sentence(a),self.sentence(b)),0,1))

    def rank(self,query,candidates):
        """Rank existing candidate term vectors, without asserting equivalence."""
        return sorted(((key,self.similarity(query,terms)) for key,terms in candidates),key=lambda x:(-x[1],x[0]))
