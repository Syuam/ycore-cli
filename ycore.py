"""Generate isolated configuration examples and check a chosen HTTPS model list."""
import re,argparse,getpass,json,os,sys,ssl,time,urllib.parse,urllib.request,urllib.error
from pathlib import Path
from datetime import datetime,timezone

def endpoint(raw):
    u=urllib.parse.urlsplit(raw.strip())
    if (u.scheme!='https' or not u.hostname or u.username is not None or u.password is not None
            or not re.fullmatch(r'(?:[a-zA-Z0-9.-]+|\[[a-fA-F0-9:]+\])(?::[0-9]+)?',u.netloc)
            or u.port==0 or u.query or u.fragment or any(ord(c)<33 or c in '\\\"' for c in raw)
            or u.path.rstrip('/') not in ('','/v1')):
        raise ValueError('Use an HTTPS origin, optionally ending in /v1, without credentials.')
    return 'https://'+u.netloc

def templates(origin,model):
    root=endpoint(origin)
    if not model or any(c.isspace() or ord(c)<32 for c in model):
        raise ValueError('Invalid model ID')
    cfg={'models':{'mode':'merge','providers':{'custom':{'baseUrl':root+'/v1','api':'openai-completions','apiKey':'${YCORE_API_KEY}','models':[{'id':model,'name':model}]}}},'agents':{'defaults':{'model':{'primary':'custom/'+model}}}}
    return {'codex.toml':'model = '+json.dumps(model,ensure_ascii=False)+'\nmodel_provider = "custom"\n[model_providers.custom]\nname = "Custom"\nbase_url = '+json.dumps(root+'/v1')+'\nenv_key = "YCORE_API_KEY"\nwire_api = "responses"\n',
            'openclaw.json':json.dumps(cfg,ensure_ascii=False,indent=2)+'\n',
            'claude.env.example':'ANTHROPIC_BASE_URL='+root+'\n# Set ANTHROPIC_AUTH_TOKEN separately in your local environment.\n'}

def export(folder,files):
    folder=Path(folder)
    folder.mkdir(parents=True,exist_ok=True)
    stamp=datetime.now(timezone.utc).strftime('%Y%m%dT%H%M%S%fZ')
    for name,body in files.items():
        target=folder/name
        if target.is_symlink() or (target.exists() and not target.is_file()):
            raise ValueError('Refusing non-regular output')
        if target.exists():target.rename(folder/(name+'.bak-'+stamp))
        with target.open('x',encoding='utf8') as f:f.write(body)

class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self,*args,**kwargs):return None

def check(base):
    url=endpoint(base)+'/v1/models'
    print('Destination:',url,flush=True)
    key=getpass.getpass('API key (hidden): ').strip()
    if not key or not key.isascii() or not key.isprintable():raise ValueError('Invalid key')
    t=time.monotonic()
    with urllib.request.build_opener(NoRedirect).open(urllib.request.Request(url,headers={'Authorization':'Bearer '+key}),timeout=15) as r:
        items=json.loads(r.read(2_000_000))['data']
        if not isinstance(items,list):raise ValueError('Unexpected model list')
        print(len(items),'models,',round(1000*(time.monotonic()-t)),'ms')
        for item in items[:100]:print(ascii(item['id']))

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('command',choices=['init','check'])
    p.add_argument('--base',required=True)
    p.add_argument('--model',default='gpt-6.2-sol')
    p.add_argument('--out',default='ycore-examples')
    a=p.parse_args()
    if a.command=='init':export(a.out,templates(a.base,a.model));print('Examples saved to',a.out)
    else:check(a.base)
if __name__=='__main__':
    try:main()
    except urllib.error.HTTPError as e:sys.exit('HTTP '+str(e.code)+' (no redirect followed)')
    except (OSError,ValueError,KeyError,TypeError,EOFError):sys.exit('Check URL, network, permissions and response format.')
