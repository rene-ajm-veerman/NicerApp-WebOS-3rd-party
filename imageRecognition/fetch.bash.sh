curl https://router.huggingface.co/v1/chat/completions \
  -X POST \
  -H "Authorization: Bearer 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" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "upro/blip",
    "messages": [
      {
        "role": "user",
        "content": [
          {
            "type": "text",
            "text": "Describe this image in detail."
          },
          {
            "type": "image_url",
            "image_url": {
              "url": "https://said.by/siteMedia/backgrounds/landscape/agnieszka-stankiewicz-VBi7cdnaMBk-unsplash.jpg"
            }
          }
        ]
      }
    ],
    "max_tokens": 100
  }'
