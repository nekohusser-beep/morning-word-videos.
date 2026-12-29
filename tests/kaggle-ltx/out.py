"""File-out without any login token: zips the run's mp4s + sheets and shows a button that hands the zip to a GitHub upload page by postMessage. Run: %run out.py"""
import base64, glob, io, zipfile
from IPython.display import HTML, display
b = io.BytesIO()
with zipfile.ZipFile(b, "w", zipfile.ZIP_STORED) as z:
    for f in sorted(glob.glob("/kaggle/working/ltx23_*") + glob.glob("/kaggle/working/ltx_timings*")):
        z.write(f, f.split("/")[-1]); print(f.split("/")[-1])
print("ZIP", b.tell())
U = "https://github.com/nekohusser-beep/morning-word-videos./upload/main/episodes/ltx"
display(HTML(f"""<button id=gx style="font-size:28px;padding:24px 60px;background:#fd0">HAND OFF ZIP</button><div id=gs style="font-size:20px">ready</div>
<script>(()=>{{const s=atob("{base64.b64encode(b.getvalue()).decode()}"),a=new Uint8Array(s.length);for(let i=0;i<s.length;i++)a[i]=s.charCodeAt(i);
const g=document.getElementById('gx'),t=document.getElementById('gs');g.onclick=()=>{{const w=window.open("{U}");t.textContent=w?'opened':'popup blocked';
const k=setInterval(()=>{{try{{w.postMessage({{ltxzip:a}},'https://github.com')}}catch(e){{t.textContent='err '+e.message}}}},2000);window.addEventListener('message',e=>{{if(e.origin=='https://github.com'&&e.data=='gotzip'){{clearInterval(k);t.textContent='delivered'}}}})}}}})()</script>"""))
