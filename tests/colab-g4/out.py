"""File-out with no login token: hands /content/out files to a GitHub upload tab by postMessage, under 24 MB a file. %run out.py name name ..."""
import base64, os, sys
from IPython.display import HTML, display
fs = [f"/content/out/{n}.mp4" for n in sys.argv[1:]]; tot = 0; js = []
for f in fs:
    b = open(f, "rb").read(); tot += len(b); js.append('{n:"%s",b:"%s"}' % (os.path.basename(f), base64.b64encode(b).decode()))
print(len(fs), "files", tot // 1024, "KB")
U = "https://github.com/nekohusser-beep/morning-word-videos./upload/main/episodes/ltx/storm-dec26"
display(HTML("""<button id=gx style="font-size:28px;padding:24px 60px;background:#fd0">HAND OFF</button><div id=gs style="font-size:20px">ready</div><script>(()=>{const F=[""" + ",".join(js) + """].map(o=>{const s=atob(o.b),a=new Uint8Array(s.length);for(let i=0;i<s.length;i++)a[i]=s.charCodeAt(i);return{n:o.n,a}});
const g=document.getElementById('gx'),t=document.getElementById('gs');g.onclick=()=>{const w=window.open('""" + U + """');t.textContent=w?'opened':'popup blocked';const k=setInterval(()=>{try{w.postMessage({clips:F},'https://github.com')}catch(e){t.textContent='err '+e.message}},4000);window.addEventListener('message',e=>{if(e.origin=='https://github.com'&&e.data=='gotclips'){clearInterval(k);t.textContent='delivered'}})}})()</script>"""))
