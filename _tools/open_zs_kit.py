#!/usr/bin/env python3
"""Unpack zs-kit.enc: the shared tools of the MG ZS EV lessons (player, voice, abbreviation table, mouse, tests) for the MG4 work.
usage: open_zs_kit.py <keys file, e.g. /home/claude/.mg4_keys.json> <output dir outside this repository>
Same key as the MG4 pages ("clean"). Never commit the unpacked files."""
import sys,os,json,base64,zlib
from cryptography.hazmat.primitives.ciphers.aead import AESGCM
k=base64.b64decode(json.load(open(sys.argv[1],encoding='utf8'))['views']['clean']); b=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'zs-kit.enc'),'rb').read()
for n,t in json.loads(zlib.decompress(AESGCM(k).decrypt(b[:12],b[12:],None)))['files'].items():
    p=os.path.join(sys.argv[2],n); os.makedirs(os.path.dirname(p),exist_ok=True); open(p,'w',encoding='utf8').write(t); print(n,len(t))
