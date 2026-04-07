class BaseModel:
    def generate(self, query, context):
        raise NotImplementedError


class SimpleLLM(BaseModel):
    def generate(self, query, context):
        context_text = " ".join(context)

        return {
            "answer": f"Query: {query}\nContext: {context_text}"
        }