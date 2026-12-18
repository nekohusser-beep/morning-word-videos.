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
# T5: always use the fp8 file (no t5_int8 is published) and keep it on the second T4 so CPU RAM holds only the DiT.
t5=pathlib.Path(sys.argv[1])/'wan/modules/t5.py'; u=t5.read_text()
u=u.replace('f"t5_{quant}.safetensors"','"t5_fp8.safetensors"').replace('f"t5_map_{quant}.json"','"t5_map_fp8.json"'); t5.write_text(u)
m=pathlib.Path(sys.argv[1])/'wan/multitalk.py'; w=m.read_text()
old="""            self.text_encoder.model.to(self.device)
            context, context_null = self.text_encoder([input_prompt, n_prompt], self.device)
            if offload_model:
                self.text_encoder.model.cpu()"""
new="""            _t5d=torch.device('cuda:1') if torch.cuda.device_count()>1 else self.device
            self.text_encoder.model.to(_t5d)
            context, context_null = self.text_encoder([input_prompt, n_prompt], _t5d)
            context=[t.to(self.device) for t in context]; context_null=[t.to(self.device) for t in context_null]"""
if '_t5d' not in w:
    assert old in w; w=w.replace(old,new)
old2="""        self.vae_stride = config.vae_stride"""
if "import gc; gc.collect()" not in w: w=w.replace(old2,"""        if torch.cuda.device_count()>1: self.text_encoder.model.to('cuda:1')
        import gc; gc.collect()
"""+old2,1)
m.write_text(w); print('t5 patched')
# Python 3.13 removed inspect.ArgSpec (only imported, never used)
w=m.read_text(); w=w.replace("from inspect import ArgSpec","from inspect import FullArgSpec as ArgSpec"); m.write_text(w); print('argspec patched')
# kokoro TTS is not used (we feed our own audio): make its import optional
g=pathlib.Path(sys.argv[1])/'generate_infinitetalk.py'; t=g.read_text()
t=t.replace("from kokoro import KPipeline\n","try:\n    from kokoro import KPipeline\nexcept Exception:\n    KPipeline=None\n",1); g.write_text(t); print('kokoro optional')
# new transformers: wav2vec2 with output_attentions needs eager attention
t=g.read_text(); t=t.replace("Wav2Vec2Model.from_pretrained(wav2vec, local_files_only=True)","Wav2Vec2Model.from_pretrained(wav2vec, local_files_only=True, attn_implementation='eager')"); g.write_text(t); print('w2v eager')
