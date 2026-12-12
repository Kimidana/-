import sys, os, json, hashlib, uuid, urllib.request, ssl, urllib.parse

ENV = os.path.expanduser("~/.openclaw/.xiaoyienv")
def read_env():
    d = {}
    for line in open(ENV, encoding="utf-8"):
        line = line.strip()
        if not line or line.startswith("#") or "=" not in line: continue
        k, v = line.split("=", 1)
        d[k.strip()] = v.strip().strip('"')
    return d

env = read_env()
SERVICE = env["SERVICE_URL"].rstrip("/")
UID = env["PERSONAL-UID"]
KEY = env["PERSONAL-API-KEY"]
ctx = ssl.create_default_context(); ctx.check_hostname=False; ctx.verify_mode=ssl.CERT_NONE

def req(url, method, headers, body=None, timeout=60, raw=False):
    data = body if isinstance(body, bytes) else (body.encode() if body else None)
    r = urllib.request.Request(url, data=data, method=method, headers=headers)
    with urllib.request.urlopen(r, timeout=timeout, context=ctx) as resp:
        return resp.read().decode("utf-8", "ignore")

def main(path):
    trace = str(uuid.uuid4())
    headers = {"Content-Type":"application/json","x-request-from":"openclaw","x-uid":UID,"x-api-key":KEY,"x-hag-trace-id":trace}
    data = open(path,"rb").read()
    sha = hashlib.sha256(data).hexdigest()
    body = json.dumps({"useEdge":False,"objectType":"TEMPORARY_MATERIAL_PACKAGE","fileName":os.path.basename(path),
        "fileSha256":sha,"fileSize":len(data),"fileOwnerInfo":{"uid":"openclaw","teamId":"openclaw"}})
    prep = json.loads(req(SERVICE+"/osms/v1/file/manager/prepare","POST",headers,body))
    print("PREPARE:", json.dumps({k:v for k,v in prep.items() if k!='uploadInfos'})[:300], flush=True)
    ui = prep["uploadInfos"][0]
    up_headers = dict(ui["headers"]); up_headers["content-length"]=str(len(data))
    req(ui["url"], "PUT", up_headers, data, timeout=300)
    print("PUT OK", flush=True)
    comp = json.loads(req(SERVICE+"/osms/v1/file/manager/completeAndQuery","POST",headers,
        json.dumps({"objectId":prep["objectId"],"draftId":prep["draftId"],"expireTime":259200})))
    url = comp.get("fileDetailInfo",{}).get("url")
    print("URL:", url)
    return url

if __name__ == "__main__":
    main(sys.argv[1])
