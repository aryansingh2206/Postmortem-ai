# app/core/retrieval.py
def search_similar(query_vector, filters):
    return endee.search(
        index="incidents",
        vector=query_vector,
        top_k=10,
        filter=filters
    )
    
def rerank(results):
    ranked = []
    for r in results:
        score = r.similarity
        if r.metadata["severity"] == "SEV1":
            score *= 1.1
        ranked.append((score, r))
    return sorted(ranked, reverse=True)
def build_context(results):
    context = ""
    for i, r in enumerate(results[:5]):
        context += f"""
[{i+1}] {r.metadata['incident_id']} - {r.metadata['title']}
{r.document}
"""
    return context
