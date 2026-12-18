# T4 has no FlashAttention: route flash_attention() to xformers (fp16) and keep the DiT in fp16.
import re,sys,pathlib
p=pathlib.Path(sys.argv[1])/'wan/modules/attention.py'; s=p.read_text()
s=s.replace("""    if (version is None or version == 3) and FLASH_ATTN_3_AVAILABLE:""","""    if not FLASH_ATTN_2_AVAILABLE and not FLASH_ATTN_3_AVAILABLE:
        dt=q.dtype; outs=[]
        for b in range(q.size(0)):
            qq=q[b:b+1] if q_lens is None else q[b:b+1,:int(q_lens[b])]
            kk=k[b:b+1] if k_lens is None else k[b:b+1,:int(k_lens[b])]
            vv=v[b:b+1] if k_lens is None else v[b:b+1,:int(k_lens[b])]
            o=xformers.ops.memory_efficient_attention(qq.half(),kk.half(),vv.half(),scale=softmax_scale)
            if o.size(1)<q.size(1): o=torch.nn.functional.pad(o,(0,0,0,0,0,q.size(1)-o.size(1)))
            outs.append(o)
        return torch.cat(outs,0).to(dt)
    if (version is None or version == 3) and FLASH_ATTN_3_AVAILABLE:""",1)
p.write_text(s)
c=pathlib.Path(sys.argv[1])/'wan/configs/shared_config.py'; t=c.read_text()
t=t.replace("wan_shared_cfg.param_dtype = torch.bfloat16","wan_shared_cfg.param_dtype = torch.float16"); c.write_text(t)
print("patched", 'FLASH' in s)
