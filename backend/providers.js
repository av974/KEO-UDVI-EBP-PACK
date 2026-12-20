export async function answer(messages) {
  const env = process.env
  const providers = [
    ['https://generativelanguage.googleapis.com/v1beta/openai/chat/completions',env.GEMINI_API_KEY,'gemini-2.5-flash-lite'],
    ['https://api.groq.com/openai/v1/chat/completions',env.GROQ_API_KEY,'llama-3.3-70b-versatile'],
    ['https://openrouter.ai/api/v1/chat/completions',env.OPENROUTER_API_KEY,'meta-llama/llama-3.3-70b-instruct:free'],
    ['https://text.pollinations.ai/openai',null,'openai']
  ]
  for (const [url,key,model] of providers) {
    const degraded = key === null
    if (!degraded && !key?.trim()) continue
    try {
      const headers = {'Content-Type':'application/json'}
      if (key) headers.Authorization = 'Bearer '+key
      const response = await fetch(url,{
        method:'POST', redirect:'error', signal:AbortSignal.timeout(6500),headers,
        body:JSON.stringify({model,messages,temperature:0.2,max_tokens:600})
      })
      if (!response.ok) continue
      const text = (await response.json()).choices?.[0]?.message?.content?.trim()
      if (text && text.length <= 8000) return {text, model:degraded?'Pollinations / '+model:model, degraded}
    } catch { /* Ne journaliser ni la requête ni la réponse. */ }
  }
  return null
}
