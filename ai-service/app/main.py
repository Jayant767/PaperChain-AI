from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
from collections import Counter
import re
app = FastAPI(title="PaperChain AI", version="1.0.0", description="Local research paper classification and analysis service")
class AnalyzeRequest(BaseModel):
    text: str = Field(min_length=80, max_length=2_000_000)
TAXONOMY = {
 "Artificial Intelligence": {"Machine Learning": ["machine learning", "neural network", "deep learning", "classification", "transformer", "large language model"], "Computer Vision": ["image recognition", "object detection", "computer vision", "segmentation"], "Natural Language Processing": ["natural language", "language model", "text generation", "sentiment"]},
 "Cybersecurity": {"Network Security": ["cybersecurity", "intrusion", "malware", "attack detection", "encryption", "authentication"], "Privacy and Cryptography": ["cryptography", "privacy", "secure multiparty", "homomorphic"]},
 "Internet of Things": {"IoT Systems": ["internet of things", "iot", "sensor node", "smart device", "edge device"]},
 "Computer Networks": {"Network Protocols": ["routing protocol", "network topology", "packet", "wireless network", "tcp", "congestion"]},
 "Blockchain": {"Distributed Ledger Technology": ["blockchain", "distributed ledger", "smart contract", "ethereum", "consensus mechanism"]},
 "Cloud Computing": {"Cloud Infrastructure": ["cloud computing", "virtualization", "container", "kubernetes", "serverless"]},
 "Data Science": {"Data Mining and Analytics": ["data mining", "big data", "data analytics", "regression", "dataset"]},
 "Software Engineering": {"Software Quality and Testing": ["software engineering", "software testing", "code quality", "microservices", "software architecture"]}
}
STOP=set('the and for with from that this these those into using based paper research study method results have were are was their which where when'.split())
@app.get('/health')
def health(): return {"ok": True, "service": "PaperChain AI"}
@app.post('/analyze')
def analyze(req: AnalyzeRequest):
    text=req.text.strip(); low=text.lower(); words=re.findall(r"[a-zA-Z]{4,}", low)
    scores=[]
    for domain, subs in TAXONOMY.items():
        for sub, terms in subs.items():
            hits=[term for term in terms if term in low]
            score=len(hits)/len(terms)
            if hits: scores.append((score,domain,sub,hits))
    scores.sort(reverse=True)
    if scores:
        score,domain,subcategory,hits=scores[0]; confidence=min(.96,.52+score*.42)
    else: domain,subcategory,confidence,hits="Computer Science","General Computing",.31,[]
    counts=Counter(w for w in words if w not in STOP); keywords=[w for w,_ in counts.most_common(10)]
    sentences=[s.strip() for s in re.split(r'[.!?]+',text) if len(s.strip())>40]
    quality=max(30,min(92,round(35+min(len(words)/150,25)+min(len(sentences)/5,20)+(8 if 'abstract' in low else 0)+(8 if 'conclusion' in low else 0))))
    methodology='Methodology-related terms detected' if any(x in low for x in ['methodology','experimental setup','evaluation metrics','we evaluate']) else 'Methodology detail may need review'
    suggestions=['Make the research gap and original contribution explicit.','Report datasets, baselines, evaluation metrics and reproducibility details.','Discuss limitations, threats to validity and ethical considerations.','Check that citations support the claims and follow the target IEEE style.']
    return {"domain":domain,"subcategory":subcategory,"confidence":round(confidence,3),"qualityScore":quality,"keywords":keywords,"summary":f"The document contains about {len(words)} words. Text signals most strongly match {domain} / {subcategory}. This is an automated screening result, not an editorial decision.","suggestions":suggestions,"methodologyIndicator":methodology,"noveltyIndicator":"Novelty requires literature review and expert assessment; not inferred from keywords.","confidenceNotes":"Confidence reflects taxonomy term matching, not a calibrated probability."}
