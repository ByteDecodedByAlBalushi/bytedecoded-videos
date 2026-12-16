import sys, os, subprocess, asyncio
from playwright.async_api import async_playwright
HTML=os.environ.get('VHTML','short1.html'); FPS=30
async def main():
    mode=sys.argv[1]
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--allow-file-access-from-files'])
        pg=await b.new_page(viewport={'width':int(os.environ.get('VW',1080)),'height':int(os.environ.get('VH',1920))})
        await pg.goto('file://'+os.path.abspath(HTML)); await pg.evaluate('document.fonts.ready'); await pg.wait_for_timeout(300)
        if mode=='stills':
            for t in sys.argv[2:]:
                await pg.evaluate(f'render({t})'); await pg.screenshot(path=f'stills/s_{float(t):06.2f}.jpg',type='jpeg',quality=80)
        else:
            t0,t1,out=float(sys.argv[2]),float(sys.argv[3]),sys.argv[4]
            ff=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','image2pipe','-framerate',str(FPS),'-c:v','mjpeg','-i','-','-c:v','libx264','-preset','veryfast','-crf','18','-pix_fmt','yuv420p','-r',str(FPS),out+'.part.mp4'],stdin=subprocess.PIPE)
            f0,f1=round(t0*FPS),round(t1*FPS)
            for f in range(f0,f1):
                await pg.evaluate(f'render({f/FPS})')
                ff.stdin.write(await pg.screenshot(type='jpeg',quality=92))
            ff.stdin.close(); ff.wait()
            if ff.returncode==0: os.rename(out+'.part.mp4',out)
        await b.close()
asyncio.run(main())
