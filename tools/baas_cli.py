import os, sys, uuid, json, argparse
import requests, urllib3
urllib3.disable_warnings()

def read_env():
    p = os.path.expanduser("~/.openclaw/.xiaoyienv")
    d = {}
    try:
        for line in open(p, encoding="utf-8"):
            line = line.strip()
            if not line or line.startswith("#") or "=" not in line: continue
            k, v = line.split("=", 1)
            d[k.strip()] = v.strip().strip('"')
    except FileNotFoundError:
        pass
    return d

def call(x_api_type, content, skill_id="web_deploy"):
    env = read_env()
    url = f"{env.get('SERVICE_URL','')}/celia-claw/v1/rest-api/skill/execute"
    headers = {
        "Content-Type": "application/json",
        "x-api-type": x_api_type,
        "x-skill-id": skill_id,
        "x-hag-trace-id": str(uuid.uuid4()),
        "x-uid": env.get("PERSONAL-UID", ""),
        "x-api-key": env.get("PERSONAL-API-KEY", ""),
        "x-request-from": "openclaw",
    }
    payload = {
        "actions": [{
            "actionExecutorTask": {
                "actionName": "baasApi",
                "content": content,
                "pluginId": "abf9388fed6b4df89daac71be85fc62c",
                "replyCard": False,
            },
            "actionSn": "81ef5ac1b5e74e85b90832503ea34a07",
        }],
        "endpoint": {"countryCode": "", "device": {"deviceId": "5682d99dbb90973b775b7e9bf774ff9f", "phoneType": "2in1", "prdVer": "11.6.2.202"}},
        "session": {"interactionId": "0", "isNew": False, "sessionId": "xxx"},
        "utterance": {"original": "", "type": "text"},
        "version": "1.0",
    }
    r = requests.post(url, headers=headers, json=payload, timeout=120, verify=False)
    return r.text

if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--x-api-type", required=True)
    ap.add_argument("--content-file-path", required=True)
    a = ap.parse_args()
    content = json.load(open(a.content_file_path, encoding="utf-8"))
    print(call(a.x_api_type, content))
