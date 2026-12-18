# Minimal stand-in for xformers.ops on Kaggle (torch 2.11 has no matching xformers wheel).
# memory_efficient_attention(q,k,v) with [B, M, H, K] tensors -> PyTorch SDPA (mem-efficient kernel, fp16 on T4).
import os, sys, site, textwrap
root=os.path.join(site.getsitepackages()[0],'xformers'); os.makedirs(os.path.join(root,'ops','fmha'),exist_ok=True)
open(os.path.join(root,'__init__.py'),'w').write("__version__='shim'\n")
open(os.path.join(root,'ops','__init__.py'),'w').write(textwrap.dedent('''
import torch
import torch.nn.functional as F
from . import fmha
def memory_efficient_attention(q,k,v,attn_bias=None,op=None,scale=None,p=0.0):
    dt=q.dtype
    q,k,v=[x.transpose(1,2).half() for x in (q,k,v)]
    o=F.scaled_dot_product_attention(q,k,v,scale=scale)
    return o.transpose(1,2).to(dt)
'''))
open(os.path.join(root,'ops','fmha','__init__.py'),'w').write("from . import attn_bias\n")
open(os.path.join(root,'ops','fmha','attn_bias.py'),'w').write(textwrap.dedent('''
class BlockDiagonalMask:
    @staticmethod
    def from_seqlens(*a,**k):
        raise NotImplementedError("multi-GPU sequence parallel is not supported by the shim")
'''))
print('xformers shim at',root)
