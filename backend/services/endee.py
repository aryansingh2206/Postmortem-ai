# app/services/endee.py
def insert_chunk(vector, metadata, text):
    endee.insert(
        index="incidents",
        vector=vector,
        metadata=metadata,
        document=text
    )
