# app/api/query.py
@router.post("/query")
def query_incident(req: IncidentQuery):
    q_vec = embed(req.description)
    results = search_similar(q_vec, req.filters)
    ranked = rerank(results)
    context = build_context(ranked)
    answer = generate_answer(req.description, context)
    return {"answer": answer}
