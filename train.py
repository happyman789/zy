"""Run from this folder to rebuild the embedded model and evaluation."""
import csv,json,pathlib
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.naive_bayes import MultinomialNB
from sklearn.metrics import classification_report,confusion_matrix
P=pathlib.Path
rows=list(csv.DictReader(open('labels.csv',encoding='utf-8-sig')))
assert len(set(r['comment'] for r in rows))==len(rows)
train,test=([r for r in rows if r['split']==s] for s in ('train','test'))
v=TfidfVectorizer(analyzer='char',ngram_range=(1,2),lowercase=False)
X=v.fit_transform([r['comment'] for r in train])
T=v.transform([r['comment'] for r in test])
def pack(a):return a.round(8).tolist()
data=dict(words=v.get_feature_names_out().tolist(),idf=pack(v.idf_),n=len(train),m=len(test),models=[])
for model in (LogisticRegression(C=5),MultinomialNB()):
    model.fit(X,[r['sentiment'] for r in train])
    y=[r['sentiment'] for r in test]
    pred=model.predict(T)
    report=classification_report(y,pred,output_dict=True,zero_division=0)
    lr=isinstance(model,LogisticRegression)
    data['models'].append(dict(name='逻辑回归' if lr else '多项式朴素贝叶斯',labels=model.classes_.tolist(),
        W=pack(model.coef_ if lr else model.feature_log_prob_),b=pack(model.intercept_ if lr else model.class_log_prior_),
        metrics=[report['accuracy']]+[report['macro avg'][k] for k in ('precision','recall','f1-score')],
        matrix=confusion_matrix(y,pred,labels=model.classes_).tolist(),examples=list(zip([r['comment'] for r in test],y,pred))))
    print(data['models'][-1]['metrics'])
raw=json.dumps(data,ensure_ascii=False).replace('<',r'\u003c')
P('model.json').write_text(raw,encoding='utf8')
page=P('index.html')
a,rest=page.read_text(encoding='utf8').split('/*START*/')
_,b=rest.split('/*END*/')
page.write_text(a+'/*START*/'+raw+'/*END*/'+b,encoding='utf8')
