# 🤖 AI Learning Hub

**Explain *any* AI concept at your exact age level — powered by Grok AI.**

Built by Harsh Kaushik as an interactive learning companion for AI concepts, from "explain it like I'm 5" all the way to graduate-level depth.

---

## ✨ What's New (v2.0)

| Feature | v1 | v2 |
|---|---|---|
| Concept explanations | Hard-coded dictionary | **Grok AI generates dynamically for any concept** |
| Dark / Light mode | Broken | **Fully working toggle in sidebar** |
| Follow-up questions | ❌ | **Multi-turn chat with Grok per concept** |
| Concept coverage | ~15 fixed concepts | **Unlimited — type anything** |
| Toy-room analogies | ❌ | **Auto-generated per concept, inspired by the ELI5 deck** |
| Age-appropriate tips | Static | **Dynamic, age-aware tip boxes** |

---

## 🚀 Quick Start

### 1. Install dependencies

```bash
pip install streamlit requests
```

### 2. Get your Grok API key

1. Go to [console.x.ai](https://console.x.ai)
2. Create an account / sign in
3. Generate an API key — Grok 3 Mini is free-tier eligible

### 3. Run the app

```bash
streamlit run ai_learning_hub.py
```

### 4. Enter your API key

Paste your `xai-xxxxxxxx` key into the **Grok AI Key** field in the sidebar. Done!

---

## 🎮 How to Use

1. **Set your age level** in the sidebar — this controls how technical Grok's explanation will be
2. **Type any AI concept** in the search bar (e.g. `Attention Mechanism`, `Diffusion Models`, `RLHF`)
3. Click **🔍 Explain** — Grok generates:
   - A toy-room / everyday analogy to make it click
   - A full age-appropriate explanation
   - A relevant tip or fun fact
4. **Ask follow-up questions** in the chat box below the explanation
5. **Explore related concepts** via the quick-chips at the bottom, or use the sidebar popular list

---

## 🧱 Architecture

```
┌─────────────────────────────────────────────────────────┐
│                    Streamlit Frontend                    │
│                                                         │
│  Sidebar          │  Main Panel                         │
│  ─────────────    │  ──────────────────────────────     │
│  • Theme toggle   │  • Concept search bar               │
│  • Age selector   │  • AI-generated result card         │
│  • Grok API key   │    - Toy-room analogy               │
│  • Popular chips  │    - Age-appropriate explanation    │
│                   │    - Dynamic tip box                │
│                   │  • Follow-up chat (multi-turn)      │
│                   │  • Related concept chips            │
└─────────────────────────────────────────────────────────┘
                         │
                         ▼
              xAI Grok API (grok-3-mini)
              api.x.ai/v1/chat/completions
```

### Grok is called twice per concept:

1. **Explanation call** — structured JSON prompt returns `concept`, `analogy`, `explanation`
2. **Chat calls** — conversational follow-up with full message history for context

---

## 🎂 Age Levels

| Level | Style |
|---|---|
| 5 years old 👶 | Playful, emoji-friendly, pure analogy |
| 10 years old 🧒 | Relatable, light intro to terminology |
| 15 years old 👦 | Correct terms, conceptual depth |
| 20 years old 🧑 | Technical accuracy, maths/code references |
| 25 years old 👨 | Graduate-level, research context, trade-offs |

---

## 🌗 Dark / Light Mode

Click **🌙 Switch to Dark Mode** (or ☀️ Switch to Light Mode) in the sidebar. The entire UI — background, cards, inputs, chat bubbles — switches instantly.

---

## 📁 File Structure

```
ai_learning_hub.py   ← The entire app (single file)
README.md            ← This file
```

---

## 🔧 Configuration

| Setting | Where | Default |
|---|---|---|
| Grok model | `call_grok()` → `"model"` key | `grok-3-mini` |
| Max tokens per response | `call_grok()` → `"max_tokens"` | `1024` |
| API timeout | `call_grok()` → `timeout` | `30s` |
| Default age level | Session state init | `10 years old` |

To switch to a more powerful model, change `"grok-3-mini"` to `"grok-3"` in `call_grok()`.

---

## 🛠️ Troubleshooting

**"Invalid API key" error**
→ Double-check your key starts with `xai-` and was copied fully from the xAI console.

**Explanation doesn't look right**
→ Try rephrasing the concept (e.g. `"RAG"` → `"Retrieval Augmented Generation"`).

**App is slow**
→ Grok API calls take 3–8 seconds. This is normal — you'll see a spinner while it thinks.

**Dark mode doesn't apply immediately**
→ Streamlit reruns the full script on toggle — this is expected behaviour, not a bug.

---

## 📜 License

MIT — free to use, modify, and share.
