"""Puts posts.json into the discussions, once each (matched by title), then fills in the links between them. Safe to run twice."""
import json, re, subprocess, sys
O, R = "Compasless", "community"
def q(s, **v):
    r = subprocess.run(["gh", "api", "graphql", "-f", "query=" + s, *sum([["-f", f"{k}={x}"] for k, x in v.items()], [])], capture_output=True, text=True); d = json.loads(r.stdout or "{}")
    if d.get("errors") or r.returncode: sys.exit(r.stdout[:400] + r.stderr[:400])
    return d["data"]
P = json.load(open("posts/posts.json")); A = json.load(open("posts/answers.json"))
repo = q('{repository(owner:"%s",name:"%s"){id discussionCategories(first:20){nodes{id name}} discussions(first:100){nodes{id title url body answer{id} comments(first:1){totalCount}}}}}' % (O, R))["repository"]
cat = {c["name"]: c["id"] for c in repo["discussionCategories"]["nodes"]}; have = {d["title"]: d for d in repo["discussions"]["nodes"]}; got = {}
for k, (c, t, b) in sorted(P.items(), reverse=True):  # the first post ends up on top
    d = have.get(t) or q("mutation($r:ID!,$c:ID!,$t:String!,$b:String!){createDiscussion(input:{repositoryId:$r,categoryId:$c,title:$t,body:$b}){discussion{id title url body}}}", r=repo["id"], c=cat[c], t=t, b=b)["createDiscussion"]["discussion"]; got[k[:2]] = d; print(k, d["url"])
for k, (c, t, b) in P.items():
    b = re.sub(r"LINK:(\d\d)", lambda m: got[m[1]]["url"], b); d = got[k[:2]]
    if d["body"].strip().replace("\r", "") != b.strip(): q("mutation($d:ID!,$b:String!){updateDiscussion(input:{discussionId:$d,body:$b}){discussion{id}}}", d=d["id"], b=b); print("updated", k)
for k, a in A.items():
    d = got[k[:2]]
    if d.get("answer") or (d.get("comments") or {}).get("totalCount"): continue
    c = q("mutation($d:ID!,$b:String!){addDiscussionComment(input:{discussionId:$d,body:$b}){comment{id}}}", d=d["id"], b=a)["addDiscussionComment"]["comment"]["id"]; q("mutation($c:ID!){markDiscussionCommentAsAnswer(input:{id:$c}){discussion{id}}}", c=c); print("answered", k)
