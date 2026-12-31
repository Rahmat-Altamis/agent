curl https://ai.hackclub.com/proxy/v1/chat/completions \
  -H "Authorization: Bearer YOUR_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "prime-intellect/intellect-4:free",
    "messages": [
      {"role": "user", "content": "Hello!"}
    ]
  }'