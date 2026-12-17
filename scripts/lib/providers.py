"""Provider adapters for multiple LLM providers."""
import os


def call(provider, model, system, messages, tools=None, max_tokens=4096):
    if provider == "anthropic":
        return _call_anthropic(model, system, messages, tools, max_tokens)
    if provider == "openai":
        return _call_openai(model, system, messages, tools, max_tokens)
    if provider == "google":
        return _call_google(model, system, messages, tools, max_tokens)
    if provider == "deepseek":
        return _call_openai(model, system, messages, tools, max_tokens,
                            api_key_env="DEEPSEEK_API_KEY", base_url="https://api.deepseek.com")
    raise ValueError(f"Unknown provider: {provider}")


def _call_anthropic(model, system, messages, tools, max_tokens):
    import anthropic
    client = anthropic.Anthropic(api_key=os.environ["ANTHROPIC_API_KEY"])
    ft = [{"name": t["name"], "description": t["description"], "input_schema": t["input_schema"]}
          for t in (tools or [])] or None
    resp = client.messages.create(
        model=model, system=system, messages=messages, max_tokens=max_tokens, tools=ft,
    )
    tc = []
    for b in resp.content:
        if b.type == "tool_use":
            tc.append({"id": b.id, "name": b.name, "args": b.input})
    text = "".join(b.text for b in resp.content if b.type == "text")
    return {"content": text, "tool_calls": tc, "stop_reason": resp.stop_reason,
            "usage": {"input_tokens": resp.usage.input_tokens, "output_tokens": resp.usage.output_tokens},
            "model": model, "provider": "anthropic"}


def _call_openai(model, system, messages, tools, max_tokens,
                 api_key_env="OPENAI_API_KEY", base_url=None):
    import openai
    kw = {"api_key": os.environ[api_key_env]}
    if base_url:
        kw["base_url"] = base_url
    client = openai.OpenAI(**kw)
    msgs = [{"role": "system", "content": system}] + messages
    ft = [{"type": "function", "function": {"name": t["name"], "description": t["description"],
           "parameters": t["input_schema"]}} for t in (tools or [])] or None
    resp = client.chat.completions.create(model=model, messages=msgs, max_tokens=max_tokens, tools=ft)
    msg = resp.choices[0].message
    tc = []
    if msg.tool_calls:
        import json
        for t in msg.tool_calls:
            tc.append({"id": t.id, "name": t.function.name,
                       "args": json.loads(t.function.arguments or "{}")})
    return {"content": msg.content or "", "tool_calls": tc,
            "stop_reason": resp.choices[0].finish_reason,
            "usage": {"input_tokens": resp.usage.prompt_tokens, "output_tokens": resp.usage.completion_tokens},
            "model": model, "provider": "openai"}


def _call_google(model, system, messages, tools, max_tokens):
    import google.generativeai as genai
    genai.configure(api_key=os.environ["GOOGLE_API_KEY"])
    gm = genai.GenerativeModel(model_name=model, system_instruction=system)
    contents = [{"role": m["role"], "parts": [m["content"]]} for m in messages]
    resp = gm.generate_content(contents)
    return {"content": resp.text, "tool_calls": [], "stop_reason": "stop",
            "usage": {"input_tokens": 0, "output_tokens": 0},
            "model": model, "provider": "google"}
