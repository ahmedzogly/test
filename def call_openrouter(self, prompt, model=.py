def call_openrouter(self, prompt, model="meta-llama/llama-3.3-70b-instruct:free"):
    payload = {
        "model": model,
        "messages": [{"role": "user", "content": prompt}]
    }
    headers = {
        "Authorization": f"Bearer {self.api_key}",
        "Content-Type": "application/json"
    }
    try:
        resp = requests.post(
            f"{self.base_url}/chat/completions",
            headers=headers,
            json=payload,
            timeout=30
        )
        resp.raise_for_status()
        return resp.json()["choices"][0]["message"]["content"]
    except requests.HTTPError as e:
        return f"❌ **API Error {resp.status_code}**\n{resp.text}"
    except Exception as e:
        return f"❌ **Unexpected error**: {str(e)}"