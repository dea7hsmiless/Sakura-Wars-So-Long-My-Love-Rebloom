from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import numpy as np,subprocess,os,json
import argparse
parser=argparse.ArgumentParser(description='Rebuild a 4x subtitle atlas from a user-provided original atlas and a local TTF.')
parser.add_argument('--atlas',required=True,type=Path);parser.add_argument('--font',required=True,type=Path);parser.add_argument('--output',required=True,type=Path)
args=parser.parse_args();root=args.output.resolve();root.mkdir(parents=True,exist_ok=True);f=args.atlas;src=Image.open(f).convert('RGBA');assert src.size==(512,128), 'Expected original 512x128 font atlas';a=np.array(src)[:,:,3];chars='!"#$%&\'()*+,-./0123456789:;<=>?@ABCDEFGHIJKLMNOPQRSTUVWXYZ[\\]^_`abcdefghijklmnopqrstuvwxyz{|}~';pos=0
atlas=Image.new('RGBA',(2048,512),(255,255,255,0));font=ImageFont.truetype(str(args.font),128);mapping=[]
for lo,hi in [(0,25),(25,50),(50,75),(75,100)]:
 xs=np.where((a[lo:hi]>8).any(axis=0))[0];runs=[]
 for x in xs:
  if not runs or x>runs[-1][-1]+1:runs.append([int(x)])
  else:runs[-1].append(int(x))
 merged=[]
 for g in runs:
  if merged and g[0]-merged[-1][-1]<=3:merged[-1]+=g
  else:merged.append(g)
 for g in merged:
  ch=chars[pos];pos+=1;x0,x1=g[0],g[-1]+1;ys=np.where((a[lo:hi,x0:x1]>8).any(axis=1))[0];y0,y1=lo+int(ys[0]),lo+int(ys[-1])+1
  if ch=='\\':
   atlas.paste(src.crop((x0,lo,x1,hi)).resize(((x1-x0)*4,(hi-lo)*4),Image.Resampling.LANCZOS),(x0*4,lo*4));continue
  bbox=font.getbbox(ch);glyph=Image.new('L',(bbox[2]-bbox[0]+8,bbox[3]-bbox[1]+8),0);ImageDraw.Draw(glyph).text((4-bbox[0],4-bbox[1]),ch,font=font,fill=255);glyph=glyph.crop(glyph.getbbox()).resize(((x1-x0)*4,(y1-y0)*4),Image.Resampling.LANCZOS);glyph=glyph.point([round(v*128/255) for v in range(256)]);tile=Image.new('RGBA',glyph.size,(255,255,255,0));tile.putalpha(glyph);atlas.paste(tile,(x0*4,y0*4));mapping.append({'char':ch,'box':[x0,y0,x1,y1]})
assert pos==len(chars),(pos,len(chars))
pack=root;atlas.save(pack/(f.stem+'.dds'),format='DDS');(root/'vector-map.json').write_text(json.dumps(mapping,ensure_ascii=True),encoding='utf-8')
