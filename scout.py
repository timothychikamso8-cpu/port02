import asyncio
import aiohttp
import time

url = ["https://api.github.com/users/torvalds",
    "https://api.github.com/users/gvanrossum",
    "https://api.github.com/users/this-user-should-not-exist-kachi-999"]

async def fetch(session,url):
    try:
        name = url.split("/")[-1]
        async with session.get(url) as response:
            if response.status== 200:
                data = await response.json()
                repos = data["public_repos"]
                return f"{name},{repos}"

            else:
                return f"{name},{response.status}"
            
            

    except aiohttp.ClientError as e:
        return f"{name},{e}"


async def main():
    async with aiohttp.ClientSession() as session:
        start = time.perf_counter()
        result = await asyncio.gather(*[fetch(session,u)for u in url])
        total = time.perf_counter() - start

    print(total)
    print(result)

asyncio.run(main())

    