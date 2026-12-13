#!/usr/bin/env python3
"""توليد أفكار أو سكريبت بنموذج لغوي محلي ومجاني عبر Ollama (بدون اشتراك).
1) ثبّت Ollama من https://ollama.com ثم شغّل: ollama pull qwen2.5:7b
2) python idea_with_ollama.py "فكرة حلقة عن الإعلام التونسي" --model qwen2.5:7b
المخرجات مسودة فقط: راجع الأسماء والأرقام والمعلومات بنفسك قبل أي استعمال."""
import argparse
import json
import urllib.request

p = argparse.ArgumentParser()
p.add_argument("prompt")
p.add_argument("--model", default="qwen2.5:7b")
p.add_argument("--host", default="http://localhost:11434")
a = p.parse_args()

system = ("أنت كاتب سكريبتات محترف. اكتب بالعربية الواضحة، بنبرة مهنية، وبهيكل: "
          "هوك قوي، متن، خاتمة. لا تخترع أسماء أو أرقاماً.")
body = json.dumps({"model": a.model, "stream": False,
                   "messages": [{"role": "system", "content": system},
                                {"role": "user", "content": a.prompt}]}).encode()
req = urllib.request.Request(a.host + "/api/chat", body, {"Content-Type": "application/json"})
with urllib.request.urlopen(req, timeout=600) as r:
    print(json.load(r)["message"]["content"])
