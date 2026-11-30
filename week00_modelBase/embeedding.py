import requests, math

def embed(text):
    r = requests.post("http://localhost:11434/api/embed", json={
        "model": "bge-m3",
        "input": text,
    })
    return r.json()["embeddings"][0]

def cosine(a, b):
    dot = sum(x*y for x, y in zip(a, b))
    na = math.sqrt(sum(x*x for x in a))
    nb = math.sqrt(sum(x*x for x in b))
    return dot / (na * nb)

v1 = embed("什么是世界上最好的编程语言")
v2 = embed("都是工具,不用分谁最好。但是我最常用的是Java")
v3 = embed("今天努力工作了")

print("维度:", len(v1))          # 1024
print("什么是世界上最好的编程语言 vs 都是工具,不用分谁最好。但是我最常用的是Java:", cosine(v1, v2))   # 应该 > 0.6
print("什么是世界上最好的编程语言 vs 今天努力工作了:", cosine(v1, v3))   # 应该 < 0.4


# 维度是向量的维度，可以理解为这是一个无法想象的1024维的向量图，有2^1024个象限，而向量就是在其中的位置。而组合在一起的每句话，就是其中的一个点。
# 将两个点通过余弦相似度计算，数值越接近1，那么就可以证明这两句话的意思是相近的。当这个维度越来越大，那么方向越靠近则意思越加相似。于是计算机就拥有了[检索]的能力