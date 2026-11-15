"""Invented end-to-end example; mocked transport, no live/model or business work."""
import argparse
import json
from pathlib import Path
import content_product as cp

def scope(sha,use):
    return {"artifact_sha256":sha,"use":use,"cohort":"synthetic","review":"independent-reported",
            "owner":"owner-reported","rights":True,"non_sensitive":True,
            "review_ref":"SYN-REVIEW","owner_ref":"SYN-OWNER"}

def demo(provided=False):
    b=cp.bridge
    fixture=json.loads((Path(__file__).parent/"fixtures/manifest.json").read_text(encoding="utf-8"))
    if provided:
        t="先写出最关键的可验证假设。\n小规模试验后再决定是否扩大投入。"
        record=b.provided_record("SYN-01",t.encode())
    else:
        record,t=b.intake.collect("SYN-01","https://example.com/test",allowed_hosts={"example.com"},
            network_authorized=True,public_scope_confirmed=True,
            transport=lambda h,path:("text/html","<p>先写出最关键的可验证假设。</p><p>小规模试验后再决定是否扩大投入。</p>".encode()))
    request={"app":"knowledge-assistant","allow_draft":True,"intent":"distill","task_id":"SYN-TASK",
        "cohort":"synthetic","record_sha256":b.canonical_digest(record),"text_sha256":record["text_sha256"],
        "category":"knowledge","read_authorized":True,"derive_authorized":True,"value":"advance",
        "comparison":"increment","identity":{"author":"synthetic fixture","title":"合成决策笔记",
        "license":"synthetic-original","source_version":"fixture-1"},"editorial":fixture["editorial"]}
    br=b.bridge(record,t.encode(),request)
    def fmt(title,opening,sections,closing):
        return {"title":title,"opening":opening,"sections":[{"text":s,"claims":refs} for s,refs in sections],"closing":closing}
    cr={"app":"content-assistant","allow_draft":True,"report_sha256":cp.digest(br),
        "scope":scope(br["knowledge_draft"]["asset_sha256"],"public-content-draft"),
        "topic":"小团队如何验证新想法","audience":"小团队创业者","thesis":"把大决定拆成可撤回试验。",
        "author_mode":"human-editorial",
        "formats":{
        "wechat":fmt("不要先扩大投入","本文以合成场景讨论决策。",[("先问哪个假设足以改变决定。",[1]),("再设计小试验，并预先约定停止条件。",[2])],"适合先做低成本试验的情形。"),
        "xiaohongshu":fmt("小团队决策两张行动卡","一个合成示例，不是经营成绩。",[("卡片一：写下要验证的一个假设。",[1]),("卡片二：限定预算并记录何时停止。",[2])],"把这两张卡用在自己的下一次决策。"),
        "douyin":fmt("投入前，先问一个问题","如果假设错了，我们还会继续吗？（合成示例）",[("找出一个会改变决定的假设。",[1]),("用小试验检查它，设好停止线。",[2])],"得到证据再决定下一步。")}}
    pack=cp.content(br,cr)
    pr={"allow_draft":True,"scope":scope(pack["content_sha256"],"commercial-product-draft"),
        "product_id":"SYN-PRODUCT","version":"0.1.0","problem":"团队缺少决策检查清单",
        "demand_hypothesis":"目标用户可能需要一页可打印工具，尚待验证","format":"checklist",
        "items":[{"action":"写下要验证的关键假设","done_when":"明确一个能改变决策的假设","claim":1},
                 {"action":"设预算、观察指标与停止条件","done_when":"试验开始前记录条件","claim":2}],
        "experiment":{"id":"SYN-EXP","cohort_id":"SYN-COHORT","currency":"CNY","start":"2026-11-01","end":"2026-11-15",
                      "min_qualified":10,"min_paid":3,"min_net":0}}
    prod=cp.product(pack,pr)
    obs={"product_sha256":prod["product_sha256"],"experiment_id":"SYN-EXP","cohort_id":"SYN-COHORT",
         "start":"2026-11-01","end":"2026-11-15","evidence_refs":["SYN-REACH","SYN-RECEIPTS"],"metrics":fixture["feedback"],
         "qualitative":[{"kind":"usability","evidence_ref":"SYN-REACH","summary":"合成反馈：希望有填写示例","proposed_change":"评审是否增加一个合成例"}]}
    return {"bridge_report":br,"content_request":cr,"content_pack":pack,"product_request":pr,"product":prod,
            "observation":obs,"pending":cp.assess(prod),"feedback":cp.assess(prod,obs)}

def main():
    ap=argparse.ArgumentParser(description=__doc__);ap.add_argument("--out",type=Path,required=True);ap.add_argument("--provided",action="store_true");args=ap.parse_args()
    cp.p.check_output(args.out)
    result=demo(provided=args.provided)
    args.out.mkdir(mode=0o700,parents=False,exist_ok=False)
    (args.out/"report.json").write_text(json.dumps(result,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
    for channel in cp.CHANNELS:
        (args.out/(channel+".md")).write_text(cp.markdown(result["content_pack"],channel),encoding="utf-8")
    (args.out/"checklist.md").write_text(cp.product_markdown(result["product"]),encoding="utf-8")
    assert result["feedback"]["calculation"]["net_after_time_cost"]=="40"
    assert result["pending"]["status"]=="pending"
    assert result["feedback"]["actual_monetization_verified"] is False
    print("Synthetic capture-to-content-to-product-to-feedback complete; no live or commercial outcome.")

if __name__=="__main__":main()
