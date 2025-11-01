import httpx

async def get_currency(currency):
    url = f"https://cbu.uz/uz/arkhiv-kursov-valyut/json/{currency}/"
    async with httpx.AsyncClient() as client:
        resp = await client.get(url)
        return resp.json()
