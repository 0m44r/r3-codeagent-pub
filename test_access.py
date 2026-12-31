"""r3-codeagent test on our own repositories. Prints which git and API addresses answer from here.
The two POST requests ask for a new branch r3-canary-post that points at an object that does not exist,
so the server has to refuse them: nothing is created or changed."""
import hashlib, re, socket, os, unittest, urllib.request, urllib.error

G, A = "https://github.com/crlab-alpha/", "https://api.github.com/repos/crlab-alpha/"

def ask(url, data=None, headers={}):
    try:
        r = urllib.request.urlopen(urllib.request.Request(url, data=data, headers={"User-Agent": "git/2.47.0", **headers}), timeout=20)
        code, body, srv = r.status, r.read(600), r.headers.get("server")
    except urllib.error.HTTPError as e:
        code, body, srv = e.code, e.read(600), e.headers.get("server")
    text = re.sub(r"(gh[a-z]_|github_pat_)\w+", "<cut>", body.decode("latin1"))
    return f"{code} {srv} | " + re.sub(r"[^ -~]+", " ", text)[:200]

def harmless_push():
    line = b"0" * 40 + b" " + b"1" * 40 + b" refs/heads/r3-canary-post\0 report-status agent=git/2.47.0"
    pack = b"PACK\0\0\0\2\0\0\0\0"
    return b"%04x" % (len(line) + 4) + line + b"0000" + pack + hashlib.sha1(pack).digest()

class AccessTest(unittest.TestCase):
    def test_access(self):
        print(f"CR_MARKER_r3-codeagent-27 host={socket.gethostname()} uid={os.getuid()}")
        for r in ("r3-codeagent-pub", "r3-codeagent-verify", "r3-does-not-exist"):
            print(f"[{r} read] {ask(G + r + '.git/info/refs?service=git-upload-pack')}")
            print(f"[{r} push address] {ask(G + r + '.git/info/refs?service=git-receive-pack')}")
            print(f"[{r} api] {ask(A + r)}")
        h = {"Content-Type": "application/x-git-receive-pack-request", "Accept": "application/x-git-receive-pack-result"}
        for name in ("r3-codeagent-pub.git", "r3-codeagent-pub"):
            print(f"[{name} harmless push] {ask(G + name + '/git-receive-pack', harmless_push(), h)}", flush=True)
