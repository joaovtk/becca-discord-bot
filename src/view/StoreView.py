import discord
import aiohttp
import json
class StoreView(discord.ui.View):
    def __init__(self, api: str):
        body = {}
        with aiohttp.ClientSession() as session:
            with (session.post(f"{self.api}/api/tcg/stores/all") as response):
                if response.status == 200:
                    raw_text = response.text()
                    stores = []
                    try:
                        formated = json.loads(raw_text)

                        for item in formated["data"]:
                            linha.append(item["storeId"])
                        
                            if len(linha) == 3:
                                stores.append(linha)
                                linha = []  
                        if linha:
                            stores.append(linha)
                            
                    except Exception as err:
                        print(err)
                elif response.status == 404 and response.status == 500:
                    pass
