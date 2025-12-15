import os
with open(FAQ_PATH, 'r', encoding='utf-8') as f:
return json.load(f)


def _build_embeddings(self, faqs):
if not faqs:
return np.array([])
texts = [q['question'] for q in faqs]
return self.embed.encode(texts, convert_to_numpy=True)


def retrieve(self, query: str, top_k: int = 1) -> List[Tuple[float, dict]]:
if self.faq_embeddings.size == 0:
return []
q_emb = self.embed.encode([query], convert_to_numpy=True)[0]
sims = (self.faq_embeddings @ q_emb) / (
np.linalg.norm(self.faq_embeddings, axis=1) * np.linalg.norm(q_emb) + 1e-10
)
idx = np.argsort(-sims)[:top_k]
return [(float(sims[i]), self.faqs[i]) for i in idx]


def generate_response(self, query: str, history: Optional[List[dict]] = None, max_length: int = 100) -> str:
# Build a simple prompt using recent history
prompt_parts = []
if history:
for turn in history[-6:]: # last few turns
role = 'User' if turn['role'] == 'user' else 'Bot'
prompt_parts.append(f"{role}: {turn['text']}")
prompt_parts.append(f"User: {query}")
prompt_parts.append("Bot:")
prompt = '
'.join(prompt_parts)


# Tokenize and generate
inputs = self.tokenizer.encode(prompt, return_tensors='pt').to(self.device)
eos = self.tokenizer.eos_token_id or self.tokenizer.pad_token_id
outputs = self.model.generate(
inputs,
max_length=inputs.shape[1] + max_length,
do_sample=True,
top_k=50,
top_p=0.95,
temperature=0.7,
pad_token_id=eos,
eos_token_id=eos,
num_return_sequences=1
)
generated = outputs[0]
text = self.tokenizer.decode(generated, skip_special_tokens=True)
# Extract the part after the last 'Bot:' marker (robust extraction)
if 'Bot:' in text:
return text.split('Bot:')[-1].strip()
# fallback
return text.strip()


def answer(self, query: str, history: Optional[List[dict]] = None) -> dict:
# Try retrieval first
hits = self.retrieve(query, top_k=1)
if hits and hits[0][0] > 0.62: # tuned threshold
score, faq = hits[0]
return {"type": "retrieval", "answer": faq['answer'], "score": score}
# else fallback to generator
gen = self.generate_response(query, history=history)
return {"type": "generation", "answer": gen, "score": None}


# quick local test
if __name__ == '__main__':
n = SimpleNLP()
print(n.answer("How do I reset my password?"))