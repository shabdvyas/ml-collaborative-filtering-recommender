"""Recommend items with user-based collaborative filtering and cosine similarity."""
import math
RATINGS={"Asha":{"AI":5,"Python":5,"Cricket":2,"Music":3},"Ravi":{"AI":5,"Python":4,"Cricket":5,"Music":2},
"Meera":{"AI":4,"Python":5,"Music":5,"Art":4},"Kabir":{"Cricket":5,"Music":4,"Art":2,"AI":2},
"Zoya":{"Art":5,"Music":5,"AI":3,"Python":3}}
def cosine(a,b):
    common=set(a)&set(b)
    if not common: return 0.0
    num=sum(a[i]*b[i] for i in common); den=math.sqrt(sum(v*v for v in a.values()))*math.sqrt(sum(v*v for v in b.values()))
    return num/den if den else 0.0
def predict(user,item,ratings=RATINGS):
    num=den=0.0
    for other,items in ratings.items():
        if other==user or item not in items: continue
        sim=cosine(ratings[user],items); num+=sim*items[item]; den+=abs(sim)
    return num/den if den else 0.0
def recommend(user,n=3,ratings=RATINGS):
    items=set(i for r in ratings.values() for i in r)-set(ratings[user])
    return sorted(((predict(user,i,ratings),i) for i in items),reverse=True)[:n]
def main():
    for u in RATINGS: print(u,"similarities:",{o:round(cosine(RATINGS[u],RATINGS[o]),2) for o in RATINGS if o!=u})
    for u in RATINGS: print(u,"recommendations:",[(i,round(s,2)) for s,i in recommend(u)])
if __name__=="__main__": main()
