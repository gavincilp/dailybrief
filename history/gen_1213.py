# -*- coding: utf-8 -*-
"""第 106 期（2026-12-13）简报生成器"""
import io, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gen_1213_data import DATE, WEEKDAY, ISSUE, WINDOW, ITEMS, STATS

OUT = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
                   f"住建动态简报_{DATE}.html")

CSS = """<style>
:root{
  --navy:#1a3a6b; --navy-d:#12294d; --navy-l:#2c5aa0;
  --warm:#faf8f4; --warm2:#f3efe7; --line:#d8d2c6;
  --text:#22272e; --muted:#666f7a; --red:#c0392b; --green:#1e7a46; --amber:#a06a1e;
}
*{box-sizing:border-box;}
body{margin:0;background:var(--warm);color:var(--text);
  font-family:"PingFang SC","Microsoft YaHei","Hiragino Sans GB","Source Han Sans SC",sans-serif;
  font-size:15px;line-height:1.78;}
header{background:linear-gradient(135deg,var(--navy-d),var(--navy) 60%,var(--navy-l));color:#fff;
  padding:26px 0 20px;border-bottom:4px solid #c8a86a;}
header .inner{max-width:1080px;margin:0 auto;padding:0 26px;}
header h1{margin:0 0 6px;font-size:27px;letter-spacing:2px;font-weight:700;}
header .sub{font-size:14px;opacity:.94;margin-bottom:3px;}
header .sub2{font-size:12.5px;opacity:.76;line-height:1.6;margin-top:6px;}
.stats{display:flex;flex-wrap:wrap;gap:10px;margin-top:14px;}
.stat{background:rgba(255,255,255,.13);border:1px solid rgba(255,255,255,.24);
  border-radius:4px;padding:6px 13px;font-size:13px;}
.stat b{font-size:17px;color:#ffe3a8;padding:0 2px;}
.wrap{max-width:1080px;margin:0 auto;padding:0 26px 50px;}
h2{font-size:19px;color:var(--navy-d);margin:34px 0 14px;padding:8px 0 8px 13px;
  border-left:5px solid #c8a86a;background:linear-gradient(90deg,var(--warm2),transparent);}
h3{font-size:15.5px;color:var(--navy-d);margin:22px 0 8px;padding-left:9px;border-left:3px solid var(--navy-l);}
h4{font-size:14.5px;color:var(--navy-d);margin:18px 0 6px;}
.lead{background:#fff;border:1px solid var(--line);border-top:4px solid var(--navy);
  border-radius:5px;padding:16px 20px;margin:22px 0 26px;font-size:14.5px;}
.lead h4{margin:0 0 8px;font-size:15px;color:var(--navy-d);}
.lead ol{margin:0;padding-left:22px;}
.lead li{margin-bottom:7px;text-align:justify;}
.warnbox{background:#fff8f2;border:1px solid #e8c9a8;border-left:5px solid var(--red);
  border-radius:5px;padding:14px 18px;margin:16px 0 22px;font-size:14px;}
.warnbox b{color:var(--red);}
.alertbox{background:#fffdf5;border:1px solid #e6d9a8;border-left:5px solid var(--amber);
  border-radius:5px;padding:14px 18px;margin:16px 0 22px;font-size:14px;}
.item{background:#fff;border:1px solid var(--line);border-radius:5px;padding:16px 20px 14px;
  margin-bottom:18px;box-shadow:0 1px 2px rgba(0,0,0,.03);}
.ititle{font-size:16.5px;font-weight:700;line-height:1.55;color:var(--navy-d);margin-bottom:8px;}
.ititle .num{color:#c8a86a;font-weight:700;margin-right:3px;}
.ititle a{color:var(--navy-d);text-decoration:none;border-bottom:1px dashed #9aa9c0;}
.ititle a:hover{color:var(--navy-l);border-bottom-color:var(--navy-l);}
.imeta{font-size:13px;color:var(--muted);padding-bottom:9px;border-bottom:1px dotted var(--line);margin-bottom:10px;}
.imeta b{color:#444c57;font-weight:600;}
.imeta .sep{color:#c3bcae;margin:0 7px;}
.tag{display:inline-block;font-size:12px;padding:1px 8px;border-radius:3px;
  color:#fff;margin-right:7px;vertical-align:1px;}
.tag-first{background:#1e7a46;}
.tag-multi{background:#a06a1e;}
.tag-cont{background:#2c5aa0;}
.tagnote{font-size:12.5px;color:var(--muted);}
.isum{font-size:14.5px;text-align:justify;margin-bottom:10px;}
.isum b{color:#12294d;}
.icmp{font-size:14px;text-align:justify;background:#fbfaf7;border:1px solid #e8e3d8;
  border-radius:4px;padding:10px 13px;color:#333a44;}
.icmp b{color:#12294d;}
table{width:100%;border-collapse:collapse;margin:12px 0 20px;font-size:13.5px;background:#fff;}
th,td{border:1px solid var(--line);padding:8px 10px;vertical-align:top;text-align:left;}
th{background:var(--navy);color:#fff;font-weight:600;font-size:13.5px;}
tbody tr:nth-child(even){background:#fbfaf7;}
td.u{font-size:12px;word-break:break-all;color:var(--muted);}
.foot{margin-top:34px;padding-top:16px;border-top:1px solid var(--line);
  font-size:12.5px;color:var(--muted);line-height:1.9;}
code{background:#f2efe8;padding:1px 5px;border-radius:3px;font-size:12.5px;
  font-family:Consolas,Monaco,monospace;color:#8a3a2a;}
ul.plain{padding-left:20px;}
ul.plain li{margin-bottom:7px;text-align:justify;}
@media print{header{background:var(--navy-d)!important;-webkit-print-color-adjust:exact;}
  .item{page-break-inside:avoid;box-shadow:none;}
  .warnbox,.alertbox,.icmp{page-break-inside:avoid;}
  body{font-size:12.5pt;}}
</style>"""

HEAD = f"""<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>住建政策每日简报 · {DATE}（第 {ISSUE} 期）</title>
{CSS}
</head>
<body>
<header><div class="inner">
<h1>住建政策每日简报</h1>
<div class="sub">{DATE}（{WEEKDAY}）· 第 {ISSUE} 期 · 面向烟台市住房和城乡建设局决策参考</div>
<div class="sub2">采集窗口：<b>{WINDOW}</b>（北京时间，按<b>挂网时间</b>计，共 24 小时，周日窗口）｜住建部首页 <code>MakeTime</code> 由 12-11 17:26:23 推进至 <b>2026-12-13 00:00:47</b>（<b>凌晨 0 点定时重建、无对应新件</b>），八栏最新政策件仍止 12-07｜8 组并行采集：住建部＋国家级、重点省份 2 组（鲁浙苏粤沪京／豫川鄂湘闽冀辽皖赣）、重点城市 8 市、武汉固定信源 11 通道、其余 15 省区、烟台基准＋台账实测、独立复查＋范围外 25 市兜底</div>
<div class="stats">
<div class="stat">今日收录 <b>{STATS['count']}</b> 条</div>
<div class="stat">首次出现 <b>{STATS['first']}</b> 条</div>
<div class="stat">多次出现 <b>{STATS['multi']}</b> 条</div>
<div class="stat">延续跟进 <b>{STATS['cont']}</b> 条</div>
<div class="stat">发文单位 <b>4</b> 家 ／ 采集组 <b>8</b> 个</div>
</div></div></header>
<div class="wrap">
"""

LEAD = """<div class="lead"><h4>本期概览</h4><ol>
<li><b>这是本系列最少见的一天：全国住建系统窗口内几乎零供给。</b>24 小时窗口内，住建部本级<b>0 条</b>（八栏 JPAAS 全部 <code>success:true</code>，最新政策件仍止 12-07）；31 个省级部门可进入的 <b>22 家</b>站点最新挂网件全部 ≤12-11 且均为公示、名单、资格审核类；重点城市 8 市中 <b>7 市零新增</b>；武汉 11 条通道全 200、全站最新仍为 12-07；范围外 25 市扫描仅南通、苏州两地有实质内容。<b>周日＋岁末双重效应</b>——12 月 13 日是周日，多数省市在周五完成本周出件，周末停更属常态。</li>
<li><b>今天收录的 3 条，全部是「回溯补获」而非「当日新挂」</b>，这一点必须在阅读时明确：南通 158号 详情页发布时间 <b>12-10 17:19</b>（列表 12-12 09:00 为静态化改写）、辽宁消防专项工具箱 <b>12-07</b>、苏州 AI 场景征集 <b>12-11 15:27</b>。三者均落在第 105 期窗口内但未被收录，本期按「文号＋标题」判重后<b>首次进入本系列正文</b>，故标【首次出现】。我们宁可标清时间，也不用「今日挂网」粉饰。</li>
<li><b>最值得立刻动手的是南通 158号。</b>它把部级 建房规〔2026〕3号 的「封顶预售＋全额资金监管＋项目公司制＋主办银行制」逐条落成 38 条实施细则，而烟台现有的 烟建住房〔2026〕16号 只做到「2/3 形象进度＋重点额度监管」，<b>项目公司制与资金不混同这一条，烟台至今没有落条</b>。这是与部级要求之间唯一的结构性缺口，且不需要新增审批环节就能补上。</li>
<li><b>辽宁消防专项工具箱，正对烟台城市更新制度空窗的口子。</b>烟更指发〔2021〕2号／3号 已失效 4 年余，接续的《深化低效用地再开发推进城市更新的实施意见》征意结束（2026-05-17）已逾 6 个月仍未印发。辽宁把「不改变建筑规模与用途即可免征求自然资源意见」「等效安全替代逐条达标」写成 13 条工具箱，<b>这两条正是烟台历史街区活化、老旧厂房改造最常卡住的地方</b>，可作为接续文件的现成章节。</li>
<li><b>烟台本埠：一个「原文更正」比任何新增都重要。</b>本轮对 烟建节科〔2023〕2号 绿建办法第三十三条裁图目视确认，原文为「2023 年 12 月 15 日施行、<b>有效期至 2026 年 12 月 14 日</b>」，而非本系列自第 90 期起沿用的「12-09」——CMS <code>sxrq</code> 时间戳被录早 5 天。<b>该件实际尚剩 2 天（12-15 起失效），是年内唯一还能赶末班车续期的文件</b>。与此同时 预制构件 烟建质安〔2023〕24号 已于昨日（12-12）届满，年内 4 件到期项中已有 <b>2 件零接续</b>（保租房 28号、预制 24号）。</li>
</ol></div>
"""

WARN = """<div class="warnbox">
<b>本期的八处口径说明</b>：①<b>窗口为 24 小时</b>（2026-12-12 07:00 — 12-13 07:10，周日）。②<b>住建部 <code>MakeTime</code> 推进但无新件</b>：由 2026-12-11 17:26:23 → <b>2026-12-13 00:00:47</b>，属凌晨 0 点定时重建特征；八栏 JPAAS 全部 <code>success:true</code>，政策发布栏首条仍为 12-07 16:45 的 建办市函〔2026〕288号，文件库首条为 12-11 17:14 的一级造价工程师注册公示（属上期窗口、且为注册公示类），标准征求栏列表显示的是<b>截止日 2027-01-05</b> 而非发布日。窗口判定一律用详情页正文「发布时间」，未用被批量改写的 <code>&lt;meta PubDate&gt;</code>。③<b>3 条均为回溯补获</b>：南通 158号（详情 12-10 17:19）、辽宁消防专项工具箱（12-07）、苏州 AI 场景征集（12-11 15:27），均在第 105 期窗口内未被收录，本期判重后首次进正文，并在此明确标注挂网时间。④<b>剔除件要点</b>：天津 12-11 14:35 科技创新成果申报（申报组织类，无制度条款）、内蒙古 12-11 第三批二星级绿建标识公告（单项目认定公布）、云南 12-11 房企双随机检查通报（检查结果）、贵州 12-11 八件暂扣安许处罚决定书（单一处罚个案）、湖北 12-11 老房子改「好房子」竞赛获奖公示、江苏 12-11 智能建造试点名单公示、南宁 南住建〔2026〕489号 技能大赛工种征集（竞赛组织）、广东 12-12 中央安全生产巡查反馈（南方日报转载）。⑤<b>广东 粤建科商〔2026〕307号</b>（城市轨道交通防洪涝设防水位评价规程征意，12-11）按「市政排水管线口径」剔除，与第 105 期口径一致。⑥<b>广西 12-11 18:03／18:05 两件标准征意</b>系第 105 期第 9、10 条的再挂，同日 11:00 的电子证书用章调整属证照运维，均不重复计。⑦<b>福建 闽建城〔2026〕21号</b>「三问于民」城市更新指导意见 12-04 带文号重挂，第 54 期（10-18）已收录同一文件、条款无实质变化，按判重不重复进正文。⑧<b>南通 158号 的时间差</b>：列表显示 12-12 09:00、详情 <code>&lt;meta PubDate&gt;</code> 为 12-10 17:19:32，本系列采「详情字段优先」规则，故归入上期窗口补获，而非「今日新挂」。
</div>
"""

ALERT = """<div class="alertbox">
<b>烟台台账：本轮三处实质发现（详见附录 3.2）</b><br>
<b>① 绿建 烟建节科〔2023〕2号 的到期日应更正为 2026-12-14（不是 12-09）。</b>门户与局站两版 PDF 第三十三条裁图目视一致：「本办法自 2023 年 12 月 15 日起施行，有效期至 2026 年 12 月 14 日」。CMS <code>sxrq</code>=2026-12-09 比原文早 5 天，本系列第 90 期曾据此判定「12-09 届满」——<b>该结论应作废</b>。当前状态：<b>仍有效，剩 2 天</b>；12-15 起失效，且九栏 2940 条标题检索<b>零续期件</b>。<br>
<b>② 预制构件 烟建质安〔2023〕24号 已于 12-12 届满，今日为「无有效期第 1 天」。</b>第四十八条裁图确认「有效期至 2026 年 12 月 12 日」；Q3 目录序 2、市司法局拟失效目录序 9 均记 12-12，续期件为零。至此住建局年内 4 件到期项中，<b>保租房 28号（11-14 届满 29 天）、预制 24号（12-12 届满）两件零接续</b>，年内仅剩中心区公租房运营 30号（12-20，剩 7 天）与公共资源交易目录、以旧换新（均 12-31，剩 18 天）。<br>
<b>③ 公租房 9号→29号 的过渡口径要说清。</b>烟建住房〔2026〕9号 已由 烟建住房〔2026〕28号 决议废止，新办法 <b>29号 自 2027-03-01 施行至 2032-03-01</b>；<b>但 9号 的 CMS 状态仍显示「有效至 2031-07-01」</b>，属过渡期口径陷阱。更关键的是准入条件已实质变化：9号 旧口径为「常住户口 3 年以上」，<b>29号 已改为「城市居民常住户口 1 年以上；或持居住证且连续缴纳城镇职工基本养老保险 12 个月以上」</b>——对外答复与政策宣传一律应以 29号 为准。另：中心区运营 30号（至 12-20）与 29号 <b>无重叠</b>，29号 只废止了 9号，中心区运营细则需单独立项。<br>
<b>另</b>：2026 年第四季度现行有效规范性文件目录<b>仍未发布</b>（门户 col43171 全量 424 条翻至末页，2026 年四季度条目 0 条，最新仍为 Q3 2026-09-30 的部门 18 件／市级 28 件）。按 2025 年节奏（Q4 于 2025-12-31 至 2026-01-06 陆续挂网），尚属正常；但若 12 月下旬照抄 Q3 口径，会把已失效的 28号、24号 与即将失效的 2号 继续列为「现行有效」，<b>建议在 Q4 目录发布前先发一份「到期清单」提示</b>。
</div>
"""


def item_html(i, it):
    return f"""<div class="item">
<div class="ititle"><span class="num">{i}.</span> <a href="{it['url']}" target="_blank" rel="noopener">{it['title']}</a></div>
<div class="imeta">{it['meta']}<br>
<span class="tag tag-{it['tag']}">{it['tagtext']}</span> <span class="tagnote">{it['tagnote']}</span></div>
<div class="isum">{it['isum']}</div>
<div class="icmp"><b>【与烟台现行政策对比】</b><br>{it['cmp']}</div>
</div>"""


SEC1 = "<h2>一、今日重点政策与动态（按对烟台住建工作的重要程度排序）</h2>\n" + \
       "\n".join(item_html(i + 1, it) for i, it in enumerate(ITEMS))

SEC2 = """<h2>二、政策追踪表（多地同类政策对比）</h2>
<table>
<thead><tr><th style="width:15%">政策主题</th><th style="width:26%">先行地区及时间</th><th style="width:24%">今日新增地区</th><th style="width:35%">主要差异</th></tr></thead>
<tbody>
<tr><td><b>商品住房销售制度（预售／现售）</b></td><td>住建部等三部门 建房规〔2026〕3号（2026-08-28，第 5 期）：封顶预售＋全部购房资金监管＋新出让土地优先现房销售＋主办银行制；上海 沪建房管〔2026〕556号（12-01，第 95 期）；烟台 烟建住房〔2026〕16号／15号（预售资金监管试点＋2/3 形象进度）</td><td>南通 2026-12-10《实施细则》（通住建房〔2026〕158号，8 章 38 条）</td><td>南通逐条对表 3号文：<b>结构封顶</b>才可申请预售（严于烟台 2/3 层数）、定金 ≤5% 且全额入监管账户、<b>项目公司制＋主办银行制＋禁止资金混同</b>、土地出让金首付 30 日内 ≥50%、在途项目按「是否已取得规划许可」分类延至 2027 年底。烟台缺「项目公司制／资金不混同」与「定金监管」两条</td></tr>
<tr><td><b>城市更新政策工具箱</b></td><td>武汉「五改四好」政策工具箱（2026-01／04／07／10 四批滚动，第 19／57／66 期等，要素类：过渡期、地价、容积率）；住建部 城市更新可复制经验清单第五批（11-24，第 89 期）</td><td>辽宁 2026-12-07《城市更新政策工具箱（消防专项）》（13 条）</td><td>武汉工具箱解决「钱与地」，辽宁工具箱解决「审批与消防」：不改变规模与用途即可免征求自然资源意见、等效安全措施替代逐条达标、历史街区活化三步法。属<b>首个以消防审验为切口的省级工具箱</b></td></tr>
<tr><td><b>住建领域人工智能应用</b></td><td>住建部等 9 部门「人工智能+城市治理」意见（建办〔2026〕71号，12-02，第 96 期）；上海 沪建科信联〔2026〕474号 行动计划（11-13，第 80 期）；青岛 2026 年 AI 应用场景公布（11-20，第 86 期）；安徽 皖建科函〔2026〕333号 场景征集（09，第 4 期）；烟台 AI 辅助招投标（10-01 施行）</td><td>苏州 2026-12-11《关于征集「人工智能+住房城乡建设」场景案例的通知》（苏州建函科〔2026〕208号）</td><td>苏州设 <b>7 个方向</b>（政务服务／设计审查／工程造价／智能建造／智慧工地／智慧住区／住房监管）并允许企业自荐，7 天内短周期收集、入围给建设支持；安徽为省级征集、青岛先行动后公布，苏州是<b>市级「收—选—推」闭环</b></td></tr>
<tr><td><b>绿色建筑标识制度有效期接续</b></td><td>四川 川建行规〔2026〕7号（12-03，第 103 期，以「评估—继续施行—全文随件」续至 2032-01-09）</td><td>—（本期无新增；烟台 烟建节科〔2023〕2号 <b>12-14 届满、零接续</b>）</td><td>四川提供了「到期不一刀切废止、评估后继续施行」的成熟模板；烟台可直接照抄其「评估报告＋继续施行通知＋全文随件」三步，无需重新起草 14 页办法</td></tr>
<tr><td><b>住宅专项维修资金</b></td><td>北京 京建发〔2026〕582号 施工许可指引（12-03）；天津 使用管理办法征意（12-08，第 103 期）；贵州 住宅维修专项资金管理实施细则（12-10，第 105 期）</td><td>—（本期无新增）</td><td>三地分别管「许可—使用—资金」三段；烟台现行 烟政办发〔2023〕32号（至 2029-01-31），无维修资金使用细则</td></tr>
<tr><td><b>既有房屋安全管理</b></td><td>湖南 湘建维〔2026〕144号 房屋安全体检（12-08，第 103 期）；新疆 既有房屋安全管理常见问答及政策汇编（12-07，第 102 期）；烟台 烟建质安〔2026〕9号 五方责任主体职责清单</td><td>—（本期无新增）</td><td>湖南把「体检」做成三级结论制度、新疆做成「工具书」，烟台以责任清单为主，缺「体检—结论—处置」链条</td></tr>
<tr><td><b>装配式与隔震减震</b></td><td>四川 川建行规〔2026〕11号 隔震减震办法（12-11，第 105 期）；住建部 隔震施工验收规范＋摩擦摆支座征意（12-09，第 104 期）；广州 装配式评价标准（12-09，第 103 期）</td><td>—（本期无新增；烟台 烟建质安〔2023〕24号 预制构件 <b>12-12 届满、零接续</b>）</td><td>四川办法与广州标准可为中国「预制＋隔震」两条线提供现成条款，烟台 24号 修订可直接吸收「产品进场检验＋见证取样」</td></tr>
<tr><td><b>公共租赁住房制度</b></td><td>天津 津住建发〔2026〕10号 公租房实施细则（12-07，第 102 期）；烟台 烟建住房〔2026〕9号（2026-03-30）→ 28号 废止 → 29号（2027-03-01 施行至 2032-03-01）</td><td>—（本期无新增）</td><td>烟台 29号 已把户口门槛由「3 年」降为「1 年或居住证＋社保 12 个月」，属本轮保障扩面的实质动作；中心区运营 30号 与之无重叠，需单独立项</td></tr>
</tbody></table>
<p style="font-size:13px;color:#666f7a;">说明：本表只比对「同一政策主题」，不代表同一文件。标签判定仍以「文号＋标题」为唯一标识，同主题多地推行不改变【首次出现】的定档，但先行地区须在条目括注与表中保留。本期收录 3 条主题各异，表内另列 5 个「零新增但状态变化」的主题，供研判使用。</p>
"""

SEC3 = """<h2>三、附录</h2>
<h3>3.1 每条动态的「与烟台相关度」评级</h3>
<table>
<thead><tr><th style="width:5%">序号</th><th style="width:24%">条目</th><th style="width:8%">相关度</th><th style="width:63%">参考价值说明</th></tr></thead>
<tbody>
<tr><td>1</td><td>南通 商品住房销售制度实施细则（通住建房〔2026〕158号）</td><td><b>高</b></td><td>烟台 16号 只做到「2/3 形象进度＋重点额度监管」，缺「项目公司制＋资金不混同」与「定金 ≤5% 入监管账户」两条硬要求，而这两条正是 建房规〔2026〕3号 的核心。158号 的 38 条是现成的对照本，可在 16号 修订时逐条比对；「在途项目按规划许可分类、延至 2027 年底」的过渡条款亦可直接借用，避免修订引发在建项目停工。</td></tr>
<tr><td>2</td><td>辽宁 城市更新政策工具箱（消防专项）</td><td><b>高</b></td><td>烟台城市更新制度空窗已 4 年余，接续文件（低效用地再开发实施意见）征意结束逾 6 个月未印发。辽宁 13 条中「不改变规模用途即免征求自然资源意见」与「等效安全替代逐条达标」两条，可直接解决烟台历史街区、老旧厂房改造的审批卡点，且无需新增审批环节，适合作为接续文件的独立章节或以联合通知先行。</td></tr>
<tr><td>3</td><td>苏州 AI＋住建场景案例征集（苏州建函科〔2026〕208号）</td><td><b>中高</b></td><td>烟台 AI 辅助招投标已全域施行 2 个月，正处「收集使用反馈、评估效果」的最佳时点。苏州的 7 方向清单与「自荐＋推荐双通道」可直接复用，形成烟台自己的场景库，并接入 2027 年建设科技计划与智能建造试点；成本仅一次征集，不涉制度新建。</td></tr>
</tbody></table>
<p style="font-size:13px;color:#666f7a;">评级口径：<b>高</b>＝可直接转化为烟台近期文件或操作规则，且时间窗口紧迫；<b>中高</b>＝规则可移植，需一次本地化适配；<b>中</b>＝方法或方向可借鉴，短期不构成直接约束；<b>中低</b>＝属系统适配或宣贯事项，不必单独发文。</p>

<h3>3.2 烟台基准台账速览（截至 2026-12-13，按原文条款＋CMS <code>sxrq</code> 双源实测）</h3>
<table>
<thead><tr><th style="width:17%">文号</th><th style="width:29%">标题</th><th style="width:10%">施行日</th><th style="width:11%">有效期止</th><th style="width:33%">今日状态</th></tr></thead>
<tbody>
<tr><td>烟建节科〔2023〕2号</td><td>烟台市绿色建筑标识认定管理办法</td><td>2023-12-15</td><td><b>2026-12-14</b></td><td><b>★到期日已更正</b>（原记 12-09 作废）：<b>仍有效、剩 2 天</b>，12-15 起失效，零续期件</td></tr>
<tr><td>烟建质安〔2023〕24号</td><td>烟台市预制混凝土构件生产质量管理实施细则</td><td>2023-12-13</td><td>2026-12-12</td><td><b>已届满 1 天</b>（零接续）</td></tr>
<tr><td>烟建住房〔2023〕28号</td><td>烟台市保障性租赁住房项目认定和使用管理规定</td><td>2023-11-14</td><td>2026-11-13（文本 11-14）</td><td><b>已届满 29 天</b>（零接续；<code>fzrq</code> 空＝期满非废止）</td></tr>
<tr><td>烟建住房〔2021〕30号</td><td>烟台市中心区公共租赁住房运营管理实施细则</td><td>2021-12-20</td><td>2026-12-20</td><td>有效，<b>剩 7 天</b>；与 29号 <b>无重叠</b>，需单独立项</td></tr>
<tr><td>烟政字〔2021〕66号</td><td>烟台市公共资源交易目录（2021 年版）</td><td>2022-01-01</td><td>2026-12-31</td><td>有效，剩 18 天；<b>未见 2026 年版</b>（市政府文件栏 107 条零命中）</td></tr>
<tr><td>烟建住房〔2026〕2号</td><td>关于进一步优化完善房地产政策的措施（含以旧换新）</td><td>2026-04-02</td><td>2026-12-31</td><td>有效，剩 18 天；补贴券 6号 同步至年底，<b>无 2027 年接续</b></td></tr>
<tr><td>烟建住房〔2026〕9号</td><td>烟台市公共租赁住房管理办法</td><td>2026-03-30</td><td>2031-07-01（CMS）</td><td><b>已被 28号 决议废止</b>，过渡至 2027-02-28；CMS 仍显「有效」属口径陷阱</td></tr>
<tr><td>烟建住房〔2026〕29号</td><td>烟台市公共租赁住房管理办法（新）</td><td><b>2027-03-01</b></td><td>2032-03-01</td><td>已印发；租金下浮 5%、新建单套 ≤60 ㎡、<b>户口门槛 3 年→1 年或居住证＋社保 12 个月</b></td></tr>
<tr><td>烟建住房〔2022〕13号</td><td>烟台市物业服务企业信用信息管理办法</td><td>2022-07-01</td><td>2025-06-30</td><td><b>空窗 531 天</b>（零替代件；前端仍标「有效」）</td></tr>
<tr><td>烟更指发〔2021〕2号</td><td>烟台市中心城区城市更新实施办法（试行）</td><td>2021-10</td><td>2022-09</td><td><b>失效 4 年 3 个月</b>；接续件（低效用地再开发实施意见）征意结束 6 个月 26 天<b>仍未印发</b></td></tr>
<tr><td>烟更指发〔2021〕3号／4号</td><td>城市更新专项资金管理办法／配套文件（试行）</td><td>2021-10-09</td><td>2022-10／2024-10</td><td>均已失效；现行仅 烟建城乡〔2026〕11号（项目管理，至 2029-10-27）＋10号（中央补助）</td></tr>
<tr><td>—（征意中）</td><td>配售型保障性住房建设管理办法（重新制定）</td><td>—</td><td>—</td><td>征意 10-16～11-17 已结束 26 天，<b>仍未印发</b></td></tr>
<tr><td>烟建节科〔2026〕1号（原）</td><td>建筑垃圾处置核准实施细则（重新制定）</td><td>—</td><td>—</td><td>征意 10-15～11-16 已结束，<b>仍未印发</b></td></tr>
</tbody></table>
<p style="font-size:13px;color:#666f7a;">另：<b>2026 年第四季度现行有效规范性文件目录仍未发布</b>——门户 col43171 全量 <b>424 条</b>翻至末页（15/15），2026 年条目 49 条中「四季度」<b>0 条</b>，最新仍为 Q3（2026-09-30，住建部门 18 件／市司法局市级目录 28 件）。按 2025 年节奏（Q4 各局于 2025-12-31 至 2026-01-06 陆续挂网），当前仍属正常区间。窗口内烟台<b>零新增</b>：局站四政策栏（65／63／814／47 条）与门户三文件栏（1 088／107／336 条）、规范目录（424 条）、意见征集（30 条）均翻至末页，合计 2 940 条标题全量核读，住建职责类零新增；门户 12-11 唯一新挂件 烟水字〔2026〕79号 为水利局职责。</p>

<h3>3.3 与上一期（第 105 期，2026-12-12）的主题变动</h3>
<ul class="plain">
<li><b>今日新增主题（新建档 3 个）</b>：①商品住房销售制度「实施细则化」（南通，把部级 3号文逐条落条）；②城市更新政策工具箱的「消防审验切口」（辽宁，首个以审批豁免为核心的工具箱）；③住建领域 AI 场景「市级收集—选优—推广」闭环（苏州）。</li>
<li><b>延续主题</b>：商品住房销售制度（+南通，由「原则文件」向「实施细则」下沉）、城市更新政策工具箱（+辽宁，由「要素工具」向「审批工具」扩展）、人工智能应用（+苏州，由「单点强制」向「全领域收集」扩展）。</li>
<li><b>本期无【多次出现】</b>：3 条均为历史未收文件，按「文号＋标题」口径属首次进正文。</li>
<li><b>已无新动态的主题</b>：住宅专项维修资金（北京 12-03 后无新增）、既有房屋安全体检（湖南 12-08 后无新增）、隔震减震（四川 12-11 后无新增）、装配式评价（广州 12-09 后无新增）、绿色建筑标识续期（四川 12-03 后无新增，烟台本地仍零接续）、行政处罚裁量（广东 12-10 后无新增）、传统村落（济南 12-11 后无新增，仍在征意）。</li>
<li><b>已移出追踪范围</b>（保留历史记录、不再新增、不计入统计）：市政公用事业与地下管网类。<b>本期剔除实例</b>：广东 粤建科商〔2026〕307号 城市轨道交通防洪涝设防水位评价规程（征意，12-11）——主体属市政排水管线口径。</li>
</ul>
"""

SEC4 = """<h2>四、未获取来源</h2>
<table>
<thead><tr><th style="width:25%">网站名称</th><th style="width:31%">链接</th><th style="width:44%">原因</th></tr></thead>
<tbody>
<tr><td>河北省住房和城乡建设厅（厅发文件／通知公告／详情）</td><td class="u">https://zfcxjst.hebei.gov.cn/hbzjt/xxgk/tzgs/tzgg/</td><td>首页 200 可读（51 KB），但栏目与全部详情页<b>均返回 412</b>（第 17 期延续）；首页可见 12-09—12-11 三条均为中央／省级会议转载稿，条款不可读，按铁律不收录</td></tr>
<tr><td>甘肃省住房和城乡建设厅</td><td class="u">https://zjt.gansu.gov.cn/</td><td>本站 <b>412</b>（JS 反爬壳页 6 473 B），curl＋UA 复测仍 412；旧域 <code>zfcxjst.gansu.gov.cn</code> DNS 不解析（000）</td></tr>
<tr><td>青海省住房和城乡建设厅</td><td class="u">https://zjt.qinghai.gov.cn/</td><td>HTTP <b>412</b>（<code>$_ts</code> 反爬壳页 2 696 B），带浏览器 UA 仍 412，连续多期</td></tr>
<tr><td>湖南省住建厅·通知公告目录</td><td class="u">http://zjt.hunan.gov.cn/zjt/xxgk/xinxigongkaimulu/tzgg/tzgg2zhyw/</td><td>目录直接返回 <b>403</b>；改走省级搜索 API（total 4 671）两页扫描，最新仍为 12-08 湘建维 144／134号，未见漏采</td></tr>
<tr><td>吉林省政府信息公开（住建厅）／政策文件栏</td><td class="u">http://xxgk.jl.gov.cn/zcbm/fgw_98022/ ；https://jst.jl.gov.cn/zwgk/zcwj/</td><td>前者栏目 JS 渲染、静态 0 条；后者 <b>404</b>（站内无此栏目），政策件只能经公示公告与民意征集两栏兜底（最新 11-23／11-24）</td></tr>
<tr><td>黑龙江省住建厅·政策解读栏</td><td class="u">https://zfcxjst.hlj.gov.cn/zfcxjst/c114792/public_list.shtml</td><td>返回「该页面不存在」跳转页（2.7 KB），<b>栏目码失效</b>，未找到替代码；公示公告与文件通知两栏正常（最新 12-07／12-09）</td></tr>
<tr><td>云南省住建厅·政策文件栏</td><td class="u">https://zfcxjst.yn.gov.cn/zfxxgk/zcwj/</td><td>仍为 <b>351 B JS 壳页</b>（<code>/zfxxgk/</code> 347 B 同），不可枚举；以 <code>/ywdt/gsgg/</code> 公示公告栏兜底（最新 12-11）</td></tr>
<tr><td>西藏自治区住建厅·政策文件栏</td><td class="u">https://zjt.xizang.gov.cn/xxgk/zcfg/</td><td>JS 壳页；<code>/xwzx/zcfg/</code>、<code>/xwzx/zcwj/</code> 目录 <b>404</b>；政策件仅能从 <code>/xwzx/tzgg/</code> 取（最新 12-11 考试报名）</td></tr>
<tr><td>新疆维吾尔自治区住建厅·2026-12 目录</td><td class="u">https://zjt.xinjiang.gov.cn/xjzjt/c113382/202612/</td><td>目录裸路径 <b>403</b>，只能经 <code>zwgk_list.shtml</code> 取条目（最新 12-07）</td></tr>
<tr><td>浙江省住建厅·公告公示 col1229165367</td><td class="u">https://jst.zj.gov.cn/col/col1229165367/index.html</td><td>接口正常但返回 136 条均为机构／负责人／预算等杂项汇编，最新 12-09（住宅设计标准征意，已在上期窗口）；政策件由「其他文件」栏交叉覆盖（最新 12-08）</td></tr>
<tr><td>杭州市住建委·消防类文件栏 col1229486232</td><td class="u">https://cxjw.hangzhou.gov.cn/col/col1229486232/</td><td>JPAAS 返回无 data 字段（延续第 105 期 404 状态），该栏不可读；消防类文件仍在主栏 1692623 内可见</td></tr>
<tr><td>宁波市住建局·通知公告 col1229322076</td><td class="u">https://zjw.ningbo.gov.cn/col/col1229322076/index.html</td><td>本期接口正常，但三栏（通知公告／最新文件／政策解读）最新均止 12-10 公示，窗口内无件</td></tr>
<tr><td>广州市住建局·部门文件 JSON 全量</td><td class="u">https://zfcj.gz.gov.cn/gkmlpt/api/all/1090?page=1&sid=1</td><td>仅取第 1 页（倒序已覆盖至 10-30），未逐页枚举；窗口内无需翻页（<code>/zjdt/zjxw/</code> 12-11 两条均为转载评优与灯光节活动）</td></tr>
<tr><td>株洲市住建局</td><td class="u">http://zjj.zhuzhou.gov.cn/</td><td>间歇可用：同分钟内 200 与 ReadTimeout 交替，首页链接未能开详情核日期</td></tr>
<tr><td>岳阳市住建局</td><td class="u">http://jsj.yueyang.gov.cn/</td><td>200 但页面 <b>GBK 编码、条目由 JS 拼接</b>，列表不可解析</td></tr>
<tr><td>襄阳市住建局</td><td class="u">http://zjj.xiangyang.gov.cn/</td><td>HTTP <b>404</b>（https 上期 502），持续不可达</td></tr>
<tr><td>连云港市住建局</td><td class="u">http://jsj.lyg.gov.cn/</td><td>首页 200，但通知公示栏 <code>/lygszfj/zwxx/list.html</code> <b>404</b>，首页栏目 JS 渲染无日期</td></tr>
<tr><td>微信公众号「烟台住建」</td><td class="u">（微信端）</td><td>窗口内未检索到对应 gov.cn 原文；按来源铁律不作条目，仅作线索</td></tr>
<tr><td>烟台市自然资源和规划局《深化低效用地再开发推进城市更新的实施意见》</td><td class="u">（市自然资源和规划局）</td><td>非住建局发文，不在巡检栏范围；住建九栏 2 940 条标题检索「低效用地」<b>零命中</b>，<b>不能据此断定未印发</b></td></tr>
</tbody></table>
"""

FOOT = f"""<div class="foot">
<p><b>判重与溯源说明：</b>本期 3 条均逐条比对全部 105 期历史简报正文条目（共 <b>684 条</b> ititle，按「文号细键 → 标题指纹 → 文号粗键＋标题相似度」三级比对），无重复收录。每条原文链接均实际打开核验：南通件 <code>&lt;meta ArticleTitle&gt;</code> 与标题一致、<code>PubDate</code> 2026-12-10 17:19:32；苏州件 <code>ArticleTitle</code>「关于征集“人工智能+住房城乡建设”场景案例的通知」、<code>PubDate</code> 2026-12-11 15:27:12；辽宁件 <code>ArticleTitle</code>「关于印发《辽宁省城市更新政策工具箱（消防专项）》的通知」、<code>PubDate</code> 2026-12-07。</p>
<p><b>标签判定：</b>【首次出现】<b>3 条</b>——按「文号＋标题」文件级口径，3 个文件在历史 684 条中均无同名记录；三者挂网时间分别为 12-10 17:19／12-07／12-11 15:27，均在第 105 期窗口内未被收录，本期属<b>回溯补获</b>，已在页头与条目内注明，未使用「今日挂网」表述。<b>本期无【多次出现】、无【延续跟进】</b>。</p>
<p><b>与上一期（第 105 期，2026-12-12）对比：</b>今日<b>新增主题 3 个</b>（商品住房销售制度实施细则化、城市更新工具箱消防切口、住建 AI 场景市级收集闭环），<b>延续主题 3 个</b>（商品住房销售制度、城市更新政策工具箱、人工智能应用），<b>无【多次出现】</b>；<b>已无新动态的主题</b>：住宅维修资金、房屋安全体检、隔震减震、装配式评价、绿色建筑标识续期、行政处罚裁量、传统村落。</p>
<p><b>采集与核验：</b>8 组并行（住建部／重点省份 2 组／重点城市 8 市／武汉 11 通道／其余 15 省区／烟台基准＋台账／独立复查＋范围外 25 市），窗口内候选 <b>7 条</b>（南通 158号、辽宁消防专项、苏州 AI 征集、南宁 489号、佛山三件、南京业委会细则、漳州吊篮办法），剔除 4 条（南宁 489号 技能大赛工种征集属竞赛组织类；佛山三件分别属招标投标案例通报、绿色建材目录、造价检查通报；南京 业委会指导细则 宁房〔2026〕108号 与漳州吊篮办法均于 12-11／12-10 挂网、属第 105 期窗口，非本期件，留痕待复审），收录 3 条。</p>
<p><b>本简报由自动化流程生成，所有内容以 gov.cn 住建部门官网原文为准；标注「待核实」处为无法从公开渠道确认的烟台本地口径，使用前请与相关处室核对。</b></p>
</div>
</div>
</body>
</html>"""

HTML = HEAD + LEAD + WARN + ALERT + SEC1 + SEC2 + SEC3 + SEC4 + FOOT
io.open(OUT, "w", encoding="utf-8", newline="\n").write(HTML)
print("written", OUT, len(HTML))
