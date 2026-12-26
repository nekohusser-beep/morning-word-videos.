"""File-out with no login token: streams /content/out files to a GitHub upload tab in 3 MB chunks (kernel callback -> postMessage).
%run out.py name name ...   then a real click on the button. The GitHub tab needs the listener in README.md."""
import base64, json, os, sys
from google.colab import output
from IPython.display import HTML, JSON, display
D = "/content/out/"; N = [n for n in sys.argv[1:]]
def chunk(n, i):
    with open(D + n, "rb") as f: f.seek(i * 3000000); return JSON({"b": base64.b64encode(f.read(3000000)).decode()})
output.register_callback("nk.chunk", chunk)
M = [[n, os.path.getsize(D + n)] for n in N]; print(M, sum(m[1] for m in M) // 1048576, "MB")
U = "https://github.com/nekohusser-beep/morning-word-videos./upload/main/episodes/ltx/storm-dec26"
display(HTML("""<button id=gx style="font-size:28px;padding:20px 60px;background:#fd0">HAND OFF</button><div id=gs style="font-size:20px">ready</div><script>(()=>{const M=""" + json.dumps(M) + """,g=document.getElementById('gx'),t=document.getElementById('gs');
g.onclick=async()=>{const w=window.open('""" + U + """');t.textContent=w?'opened':'popup blocked';if(!w)return;const F=[];
for(const [n,z] of M){const a=new Uint8Array(z);let o=0;for(let i=0;i*3000000<z;i++){const r=await google.colab.kernel.invokeFunction('nk.chunk',[n,i],{});const s=atob(r.data['application/json'].b);for(let k=0;k<s.length;k++)a[o+k]=s.charCodeAt(k);o+=s.length}F.push({n,a});t.textContent='read '+F.length+' of '+M.length}
const got=new Set();window.addEventListener('message',e=>{if(e.origin=='https://github.com'&&e.data&&e.data.got){got.add(e.data.got);t.textContent='delivered '+got.size+' of '+M.length}});
setInterval(()=>{const f=F.find(f=>!got.has(f.n));if(f)w.postMessage({clip:f,of:M.length},'https://github.com')},1500)}})()</script>"""))
