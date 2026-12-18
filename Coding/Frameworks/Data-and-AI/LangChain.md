---
id: coding.frameworks.data-and-ai.langchain
title: "LangChain"
type: reference
domain: Coding
related:
  - Coding/Languages/General-Purpose/python.md
---

# LangChain

## Kapan dipakai
Aplikasi LLM: agent dengan tools, RAG, structured output, dan ganti provider model. Untuk satu panggilan model sederhana, SDK provider sering cukup. Untuk workflow stateful yang kompleks, pakai LangGraph.

## Sintaks inti (v1)
```python
from langchain.agents import create_agent
from langchain.tools import tool
from pydantic import BaseModel

@tool
def get_stock(sku: str) -> int:
    """Ambil jumlah stok untuk sebuah SKU."""
    return inventory.get(sku, 0)

class Answer(BaseModel):
    sku: str
    qty: int

agent = create_agent(
    model=model,                 # chat model dari provider package
    tools=[get_stock],
    system_prompt="Jawab berdasarkan data tool.",
    response_format=Answer,
)
result = agent.invoke({"messages": [{"role": "user", "content": "Stok A1?"}]})
print(result["structured_response"])
```

## Perubahan v1
- `create_agent` menggantikan pola agent lama; `prompt` menjadi `system_prompt`.
- Middleware (`before_model`, `wrap_tool_call`, `HumanInTheLoopMiddleware`) untuk kustomisasi.
- Chains lama (`LLMChain`, dll.) pindah ke paket `langchain-classic`.

## Idiom
- Docstring dan type hint tool yang jelas; itu yang dibaca model.
- Provider package terpisah (mis. `langchain-openai`, `langchain-anthropic`).
- Persistensi percakapan dengan checkpointer LangGraph.

## Pitfalls
- Menyalin tutorial pra-v1.
- Loop agent tanpa batas iterasi atau biaya.
- Prompt injection dari dokumen RAG; batasi hak akses tool.
- Chunking dan retrieval buruk disalahkan ke model.

## Tooling dan testing
- Tracing dan eval: LangSmith.
- Unit test tool sebagai fungsi biasa; uji agent dengan fake model dan dataset eval.
