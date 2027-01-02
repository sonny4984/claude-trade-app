import sys,os,asyncio,certifi
certifi.where=lambda:'/root/.ccr/ca-bundle.crt'
import edge_tts
async def main(text,out,voice='ko-KR-InJoonNeural'):
    c=edge_tts.Communicate(text,voice,proxy=os.environ.get('HTTPS_PROXY') or os.environ.get('https_proxy'))
    await c.save(out)
asyncio.run(main(sys.argv[1],sys.argv[2]))
