# def filter_chunks(chunks, min_score, top_k):
#     filtrado = []
#     for chunk in chunks :
#        if chunk["score"] >= min_score:
#             filtrado.append(chunk)

#     filtrado.sort(key=lambda c: c["score"], reverse=True)
#     return filtrado[:top_k]