# 信源与通道速查（住建政策每日简报 · 子代理必读）

> 本文件放在仓库 `history/` 下，供**云端任务与本地任务**的子代理共同读取。
> 云端沙箱读不到本机的工作区笔记，凡涉及「官网真实入口 / 不可达站点 / 已破解接口 / 内容校验陷阱」的知识，一律以本文件为准，并**每期复核、按实修正**（本文件随仓库同步）。
> 最后核对日期：2026-12-08

---

## 一、真实入口（任务给定域名常有误，判「不可达」前先探实域）

| 地区 | 实域 | 备注 |
| --- | --- | --- |
| 山东 | `zjt.shandong.gov.cn` | 检索通道 jsearch 索引止于 2019 已失效；**xxgk `search.jsp` 本期返回「共0条记录」、`/module/xxgk/tree.jsp` 与 `dynamic.js` 均 404** → 省级政策文件改走首页「政策文件」静态栏＋RSS |
| 上海 | `zjw.sh.gov.cn` | **任务常用的 `zjw.sh.cn` 系误域**；政策文件栏标题/日期须核正文文号＋落款 |
| 浙江 | `jst.zj.gov.cn` | `zjt.*` 不可达 |
| 四川 | `jst.sc.gov.cn` | |
| 河南 | `hnjs.henan.gov.cn` | 列表可达，DNS 偶发失败 |
| 河北 | `zfcxjst.hebei.gov.cn` | 政策域 |
| 天津 | `zfcxjs.tj.gov.cn` | `zj.tj.gov.cn` 不可达 |
| 江苏 | `jsszfhcxjst.jiangsu.gov.cn` | 主域 `jst.jiangsu.gov.cn` 超时 |
| 青岛 | `sjw.qingdao.gov.cn` | |
| 苏州 | `zfcjj.suzhou.gov.cn` | |
| 宁波 | `zjw.ningbo.gov.cn` | |
| 济南 | `jncc.jinan.gov.cn` | |
| 杭州 | `cxjw.hangzhou.gov.cn` ＋ `fgj.hangzhou.gov.cn` | 双站 |
| 广州 | `zfcj.gz.gov.cn` | 主域曾 DNS 失败 |
| 深圳 | `zjj.sz.gov.cn` | 列表页 HTML 已内联渲染，可直接解析 |
| 武汉 | `zgj.wuhan.gov.cn` | 固定信源，直连 200 无需代理；「五改四好」专题 `/ztzl/wgshcsgx/` 实为 JS 跳转壳页（74B）→ 真实政策目录取 `/ztzl/wgshcsgx/zcwj_csgx/`；**长期漏采盲区：市府规范性文件（武政〔2026〕X号）藏在 `/xxgk/zcfgyjd_1/qtzdgkwj/` 的动态 JSON 列表（约 110 条）里，任何静态栏目都不列**，须直读该 JSON |
| 安徽 | `dohurd.ah.gov.cn` | **`zjt.ah.gov.cn` 为错域（000）**；列表接口 `/site/label/8888?labelName=publicInfoList&siteId=6804621&organId=6991&catId=<栏目ID>`（须带 Referer＋X-Requested-With） |
| 贵州 | `zfcxjst.guizhou.gov.cn` | **`zjt.guizhou.gov.cn` DNS 不解析（000）**；政策文件 `/zwgk/zcwj/` 经 meta Refresh 跳 `/zwgk/zcwj/zxwj/`；公告公示栏 JS 壳页 |
| 临沂 | `lyjs.linyi.gov.cn` | 列表页静态含日期，但**列表日期≠详情发布日期**（实例：列表 10-15、详情 `<发布日期>` 10-12），须逐条打开详情 |
| 南京 | `fcj.nanjing.gov.cn` | 住建职责在**住房保障和房产局**（非 zjj/jsj）；新闻列 `./dtxx/zwdt/`、`./dtxx/mtdt/`（相对链接须补域根） |
| 东莞 | `zjj.dg.gov.cn` | gkmlpt 为 Vue 渲染（接口 404/405）；**门户镜像 `www.dg.gov.cn` 亦不可用** → 该市本期难以核验 |

| 宁夏 | `jst.nx.gov.cn` | 原 `zjt.nx.gov.cn` 为**错域** |
| 云南 | `zfcxjst.yn.gov.cn`（备用） | 备用域间歇可达 |
| 吉林 | `jst.jl.gov.cn` | 旧域 000 |
| 辽宁 | `zjt.ln.gov.cn` | |
| 青岛 | `sjw.qingdao.gov.cn` | 独立 TRS 站：通知公告 `/cxjsj1/cxjsj35`、工作动态 `/cxjsj1/cxjsj36`（列表项内联渲染，日期格式 `[YYYY-MM-DD]`）；门户 `gkml` 仅作镜像（285B JS 壳页） |
| 烟台 | `zjj.yantai.gov.cn` ＋ 门户 `www.yantai.gov.cn` | 门户规范目录主栏为 **col43171**（tagId=「当前栏目列表」）；`col99947`/`col11807` 返回「模版内容不能为空」 |

## 二、长期不可达 / 半盲区（截至 2026-10-15；每期复核）

- **甘肃** 412（JS 反爬 `$_ts`）；**河北** 412（列表与详情，仅能经渲染取标题＋文号；首页 200）；
- **广东省住建厅 `zfcxjst.gd.gov.cn`**：HTTPS(443) TLS 握手停滞、HTTP(80) 返回 Empty reply（curl exit 52），三个 A 记录均失败 → **本沙箱出口不可达，判定为间歇性/出口 IP 相关故障**（10-14/10-15 期曾可用），须每期复查；
- **青海** 412（间歇）；**上海** TLS 握手失败（间歇）；**广州** WAF 420（IP 级黑名单，`gkmlpt` 子系统亦 420）；
- **黑龙江** 420（根域偶发 200、子路径稳定 420）；**2026-11-08 复测：子路径转为 TLS 直接断开 / ReadTimeout，非 420** → 两期连续不可达，改经省级政府门户 `www.hlj.gov.cn` 政策库反查；**成都** `cdzj.chengdu.gov.cn` 412；
- **河南 / 安徽** DNS 偶发失败；**厦门** `js.xm.gov.cn` DNS 失败；
- **常州** `zjj.changzhou.gov.cn` 000（连接超时）；**绍兴／泉州／洛阳／襄阳／宜昌／绵阳／大连／唐山／株洲** 住建局域本沙箱 DNS 无法解析；**芜湖** 420；

- **新疆** `zjt.xinjiang.gov.cn` 列表页标题由前端 JS 异步填充（`<a>` 无 title 文本，须逐条打开详情页读 `meta ArticleTitle`）；**内蒙古** `/zwgk/zcwj/` 政策文件目录为 JS 渲染壳页（仅通知公告栏可读）；
- **上海**「主动公开文件」`/zdgk/index.html` 为 JS 分页壳页（仅取回首页 10 条，未逐页翻取）；
- **东莞** `zjj.dg.gov.cn/gkmlpt/` 为 Vue 前端渲染（api 参数未知返回空）→ 改用门户镜像 `www.dg.gov.cn` 替代核验。
- → 上述站点可作为「低更新期」佐证，但**必须在简报末尾「未获取来源」清单列明**（网站名＋链接＋原因），不得跳过。

### 协议降级通道（2026-10-15 复证实证）

- **山东** `https://zjt.shandong.gov.cn`（解析 IPv6）返回 **000** → 改 **http://** 明文端口 200 正常；xxgk 接口 `POST /module/xxgk/search.jsp` 经 http 可用。
- **湖南** `zjt.hunan.gov.cn`、**江西** `zjt.jiangxi.gov.cn`：**HTTPS(443) 不可建连**（湖南 TLS 握手停滞；江西 `unsafe legacy renegotiation disabled`）→ **HTTP(80) 正常**。
- **云南** `zfcxjst.yn.gov.cn` 正文页 gzip 未声明 Content-Encoding，须先 `gzip.decompress()` 再解析。

## 三、已破解接口（省时关键）

- **住建部**：索引页为 JS 壳 → JPAAS 接口
  **正确路径（2026-10-15 实测）** `.../api-gateway/jpaas-publish-server/front/page/build/unit?...&webId=86ca573ec4df405db627fdc2493677f3&tplSetId=fc259c381af3496d85e61997ea7771cb&pageType=column&tagId=<栏目-list|内容1>&editType=null&pageId=…`，curl 加 `--compressed`。
  ⚠️ 旧路径 `/front/page/build/unit`（无 `api-gateway/jpaas-publish-server` 前缀）**已失效，返回 404/400**。栏目标题须强制 UTF-8 解码 `response.content`（壳页声明 ISO-8859-1，直接解码会把 tagId 乱码化导致接口返回空）。首页 `<meta MakeTime>` 可直接读。
  ⚠️ **`pageId` 不能凭规律填数字（2026-10-16 复证）**：栏目页内置 `queryData` 中的 `pageId` 为**哈希串**（政策文件库 `vhiC3JxmPC8o7Lqg4Jw0E`、工作动态 `919e942639b5477d96e4c97471c61d9f`）。误填数字（如 2107）→ 返回 `{"success":false,"code":"200","data":{}}`。**正确做法：先 curl 栏目 `index.html`，正则提取 `queryData="...pageId:'XXX'...tagId:'YYY'"`，再用该 pageId+tagId 调接口**。
  ⚠️ **文件库列表「发文日期」≠挂网时间（2026-10-16 复证）**：同一条《施工安全监督书电子证照标准》列表发文日期显示 10-10，`<meta PubDate>` 实为 10-15 10:00。**判定窗口内新增必须逐条打开详情页读 `<meta PubDate>`**，不能只看列表「发文日期」。
  栏目实测口径：`/gongkai/zc/wjk/` 政策文件库、`zqyj` 标准征求意见、`bzgg` 标准公告。
  ⚠️ 住建部本级**不设独立司局子栏目**，`/jigou/...`、`/sitemap.xml` 等路径 404，勿按规律拼装。

- **JPAAS 通用**：浙江 webId=3162、tplSetId=ruXYFpsVFzDi3ZOOn2U3E，**必须带 `editType=null`**；tagId 因栏目而异（建设动态/市县新闻/**其他文件**用「栏目列表list」，政策文件/标准公告/公告公示/民意征集用「当前栏目列表1a」）。宁波为 jQuery 序列化 GET（webId=3516、tplSetId=dzPj91zLBJ8Wn1v1VPH5n，非 queryData 包裹）。
  **2026-10-16 实测补充（浙江）**：①首页/栏目页**须带浏览器 User-Agent**，裸 curl → 403；②接口路径须为 `/api-gateway/jpaas-publish-server/front/page/build/unit`，**`pageId` 须纯数字**（不带 `col` 前缀）、**`tagId` 须 URL 编码**（中文未编码返回 404）、须带 `parseType=bulidstatic`；③**征求意见类条目的正文链接须用 `jpaas-jsurvey-web-server`（非 `jpaurvey-web-server`）**：`http://jst.zj.gov.cn/api-gateway/jpaas-jsurvey-web-server/front/dczj/showJsurveys.do?formId=<formId>`；用错前缀返回 404。公告公示栏（col1229165367）用 `当前栏目列表1a`。
  **2026-10-16 实测补充（宁波）**：列页 `queryData` 内含**纯数字 pageId**——通知公告 1229322076／最新文件 1229325543／政策解读 1229325563，配 `tagId=zjj_相关内容` 才返回数据；直接用首页 tagId（如 `zjj_通知公告`）返回 `success:false` 空。
- **济南 JCMS**：webId=19、tplSetId=DuKGsvX0nYD3oa3O9M4Y2、tagId=「当前栏目信息列表」；通知公告 pageId=40602、工作要闻 40601；意见征集 col42446 返回空。
  **2026-10-31 实测补充（教训：10-31 期漏采济建发〔2026〕41号）**：①`/col/col40602/index.html` 是 JS 空壳（4589 B，无条目），curl 直取必空，必须调 JPAAS；②**调用必须带 `paramJson={"pageNo":1,"pageSize":30}`（URL 编码）**，不传该参数时接口只返回 15 条且混入 2026-01 旧条目（排序按"置顶"优先，日期乱序），窗口内新文极易被挤出视野 → **建议 pageSize≥30 并逐条读日期后再判窗口**；③列表条目结构为 `<li><a href title>TEXT</a><span class="f_right">YYYY-MM-DD</span></li>`（与烟台 `<a class="fl">` 结构不同，切勿套用同一正则）；④详情页 `<meta name="PubDate">` 精确到分钟（如 41号=2026-10-30 21:59），晚于列表日期的条目以 PubDate 为准；⑤站点证书链不完整，requests 需 `verify=False`、Playwright 需 `ignore_https_errors=True`，否则 `ERR_CERT_AUTHORITY_INVALID`；⑥`dataproxy.jsp` 返回 403，不可用。
  另：**工作要闻 40601 前两条为 mp.weixin.qq.com 外链**（非 gov.cn 原文），按来源铁律不采，但需注意其条目占比。
- **杭州双站**：cxjw 最新政策/通知在 `/col/col1692623/art/2026/…`（**首页 title 已内联，可直接抓 art 链接，无需调 JPAAS**）；`fgj.hangzhou.gov.cn` 同理可读（房产交易 col1229265248、通知公告 col1229243551）。
- **青岛 TRS 正则**：列表页 `<li trs-attr="chip">` 内联渲染，正则 `<a ... href="..." title="...">.*?div_list_li_width_right'>[YYYY-MM-DD]`；通知公告 `/cxjsj1/cxjsj35`、工作动态 `/cxjsj1/cxjsj36`。
- **深圳内联列表**：`<li><a title="..."><span>YY-MM-DD</span></li>`，**日期为两位年（26-10-15）**；`index_1.html` 分页 404，默认列表已含近 20 条。

- **山东**：xxgk 接口 `POST /module/xxgk/search.jsp`（infotypeId：通知公告 SD1002／工作动态 SD1003／政策文件 SD0202／政策解读 SD020207…；jdid=407、divid=div160091、currentnum=1）；规范性文件独立栏 `GET /col/col293162/index.html?vc_xxgkarea=113700000045030270`。
- **江苏**：`POST /module/xxgk/search.jsp`（jdid=34、divid=div52043、currentnum=1，**须带完整浏览器头**）。
- **湖北** `zcwj.json` 接口；**湖南** 通知公告静态页 ＋ 省级搜索 API；**江西** `POST /queryList`（文章 `/{channel}/pc/content/content_{id}.html`）；**辽宁** 首页 `ywlist`。
- **烟台 zjj**：JCMS GET（webId=179、tplSetId=GC2egDexn2qAbtVty6wAZ），tagId 须为「当前栏目list」；翻页把 `pageNo` 嵌入 `paramJson={"pageNo":2,"pageSize":10}`；**接口 `pageId` 必须为纯数字**（如 22907，带 `col` 前缀返回 `success:false`）；政策文件栏 col22907。
  **2026-10-16 实测修正**：路径须带前缀 **`/api-gateway/jpaas-publish-server/front/page/build/unit`**（只写 `/front/page/build/unit` 会回落到首页模板 11212B 壳页），且须带 `parseType=bulidstatic`。栏目页 HTML 本身为 JS 壳页（无内联条目），日期/标题须经该接口取回。
  **踩坑**：烟台 烟建住房〔2026〕16号（2026-10-15 预售资金监管细则）正文为 **24 页扫描版 PDF（无文字层）**，条款无法核读，只能核实标题/文号/发布日期。
  **2026-11-08 口诀（tagId 大小写敏感）**：局站 `zjj.yantai.gov.cn` 用 **「当前栏目list」**（小写 l）；市政府门户 `www.yantai.gov.cn` 用 **「当前栏目列表」**（中文「列表」）。两者均须 `pageType=column` ＋ `editType=null`，且 `paramJson` 必须是**无空格紧凑 JSON**，否则返回 `success:false`。
- **烟台市政府门户**：webId=1、tplSetId=uo2n7cvvGR8iPKdzxdBuu；正确列 ID：市政府文件 col99959、市府办文件 col99961（勿用 99954/99955）。门户列页面会间歇重定向首页 → 改用 API 或文章页加 `?t=时间戳`。文件正文实体多为 PDF，其 `<meta PubDate>` 为 CMS 迁移时间，**不可作发布时间**。

## 四、内容校验陷阱

- **上海**：政策文件栏发布日期是**挂网日期**，须核对正文文号＋落款；文件页 `<title>` 仅栏目名，不能据以判标题一致性。
- **广东地市**（佛山 `fszj.foshan.gov.cn`、中山 `jsj.zs.gov.cn`）：正文页 `<title>` 仅「XX市住房和城乡建设局」，标题一致性须以**正文主体**核对。
- **同一文件双门户重复挂网**（东莞 `zjj.dg.gov.cn` 与 `www.dg.gov.cn`）→ 按文号/文件名比对，**不看 URL**。
- **范围外城市域名陷阱**：无锡（`zjj.wuxi.gov.cn` 实为**民族宗教事务局**）／泰州（`zjj.taizhou.gov.cn` 实为**市政府**）／扬州／聊城的 `zjj.*` 域名**实际归属非住建局**，勿误采；
  **反例（勿误判）**：南通住建局真域为 `zj.nantong.gov.cn`（**不是** `zjj.*`），可用；**台州与泰州同为 `zjj.` 前缀、易混**，采前必核站点标题是否含「住房和城乡建设」；
  **威海**：`zjj.weihai.gov.cn` 出现 **302 循环镜像**（形如武汉旧态），跟随时须限深 3 跳并保留原始 Referer。
- **广西** https 502 → **须用 http**（根域 gxcic.cn 非 gov.cn，不可用）；**贵州** TRS-IRS 会返回「系统错误」→ 改 IGI 接口；**海南** 通知公告为 iframe 嵌套；**山西** 征意栏链接用单引号 `href='./202610/t…shtml'`；**云南** 页面 gzip 未声明 Content-Encoding，须先 `gzip.decompress()` 再解析，否则标题乱码致校验误判。
- 政务门户「调查征集」页多为**表单壳页**（200 无正文）→ 检索同域 `/IGI/upload/file/` 下 docx/pdf 附件。

## 五、必守铁律

1. **来源只能是 gov.cn 住建部门官网原文**，禁新闻/门户/自媒体/聚合站转载（内容相同亦不可用）；找不到 gov.cn 原文宁可放弃该条。
2. **每一条必须可溯源至子代理报告的原文链接**。严禁凭领域常识补写主题、或按栏目路径规律拼装 URL。
3. 生成后**双重核验**：① 全量链接实测（状态码＋标题一致性）；② 把 HTML 内每条 `<div class="ititle">` 链接与子代理报告交叉比对（这一步是充分条件）。
4. 判断「是否已收录」一律按**文号／标题**比对，不依赖 URL。
5. **列表页只能由 `history/build_brief_list_cloud.py` 数据驱动生成，严禁手改 HTML**；改完必须同步 `history/issues_index.json` 并 `cp 住建简报列表.html index.html`。

### 2026-11-09 期新增／修正（第 73 期实测）

- **海南**：质量安全栏真实入口 `/szjt/0407/list2.shtml`（静态列表，日期内联，详情 `<meta PubDate>` 精确到秒）。**陷阱：通知类正文落款可早于挂网日 5—9 天**（实例：11-08 21:38 挂网、落款 10-30），时间须双记。
- **陕西**：公告公示真实路径 **`/sy/zcwj/gsgg/`**（`/sy/zcwj/gggs/` 为 404，勿凭语序拼装）。附件常为 **Word 97-2003 二进制 .doc**（沙箱无 antiword，可用 `olefile` 读 `WordDocument` 流后按 utf-16-le 解码取正文）。
- **山东**：本期 https 与 http **均为 502**（11-05 前 http 可读）；首页可读时 `Maketime` 可作「最后静态化时间」佐证，但 `col102884/102885` 壳页自身 Maketime 滞后，不可单独据此判零新增；`/rss/` 404，删除「RSS 通道」表述。
- **广东**：本期 https／http 均 200，应从「长期不可达」降级为「间歇性，每期首探」；文件通知栏 `/xxgk/wjtz/index.html` 静态内联约 15 条**无列表日期**，日期须读详情 `<meta PubDate>`；`/xxgk/gsgg/` 为壳页。
- **湖北**：`/zfxxgk/zc/qtzdgkwj/zcwj.json` 达 **1 576 条／1.2 MB**，可直接取前 N 条判窗口（字段 `PUBDATE`）；规范性文件 `gfxwj/zcwj.json` 仅 169 条。
- **江西**：`/queryList` 恒返 0，改读各栏 `-articleList.json`（`pubDate` 精确到分钟，`metadata.xxgk_filenumber` 为文号）。
- **武汉**：`/xxgk/zcfgyjd_1/qtzdgkwj/zcfg.json` 110 条可直接枚举，字段 `DOCRELTIME／FILENUM／FILENAME／URL`；**注意其时间字段为文件成文日，URL 年月才是挂网月份**。
- **深圳**：https 全线 **502**（含首页与 `/xxgk/tzgg/`），本期未能核验。
- **黑龙江**：`zjt.hlj.gov.cn` 连续第三期不可达（TLS 后读超时）；可用域 **`zfcxjst.hlj.gov.cn`**，栏目码 公示公告 `c114764`／文件通知 `c114765`／住建厅要闻 `c114759`／政策解读 `c114792`。
- **天津**：通知公告页正文为 `var item_<id> = {title, fileNum, url, doctime};` 内联全量数组（1 711 条），可正则直解，无需翻页。
- **住建部**：先读首页 `<meta name="MakeTime">`，与上期同值即可快速判定「部本级无更新」，再决定是否调 JPAAS，可省 5—8 次请求。

### 2026-11-11 期新增／修正（第 75 期实测）

- **福建**：真实文件路径须按列表页相对路径解析——`/xxgk/zxwj/` 列表项形如 `../zfxxgkzl/xxgkml/xzxk_3797/202611/t20261110_7246830.htm`，**直接改写为根路径 `/zfxxgkzl/…` 或 `/xxgk/zxwj/202611/…` 均返回 404（实测均为 2 字节空响应）**，只有保留 `../` 的原始相对路径 200 且正文可读。采前务必从列表页原样取 href。
- **浙江**：「其他文件」栏（col1229129246）tagId 实为 **「栏目列表list」**（用「当前栏目列表1a」返回「模版内容不能为空」）；政策文件 col1229159074 用「当前栏目列表1a」正常。**公告公示 col1229165367 页面与接口均只返回机构介绍条目，无公告列表** → 该栏本期仍无法核验。
- **辽宁**：`/zjt/tfwj/cswj/<id>/index.shtml` 详情页正文可直接从页面主体解析（无 iframe），`<meta PubDate>` 仅到日。
- **青海**：通知公告栏部分条目**直接挂 PDF**（如 `/xwdt/tzgg/202611/P020261110580351211321.pdf`），正文为扫描件无文字层，须 `pdftoppm` 转图后逐页目视核读；**务必核对末页印发日期与正文落款**（本期落款 2026-09-08、挂网 2026-11-10，相差 2 个月）。
- **安徽**：通知公告 `/wjgk/tzgg/<id>.html` 静态可读，正文在 `id="zoom"`；无独立文号的名单类文件以「征集通知文号」为上位依据。
- **烟台**：政策法规栏（col22907）**新设子栏 `col22894《城市更新》`（同栏目体例，30 条）**，须纳入常态巡检；该栏详情页正文常为壳页，正文可能在页面内嵌 `var pdfUrl`（烟更指发〔2021〕2／4号 即此），取 `pdfUrl` 指向的 `/cms_files/jcms1/web179/site/attach/…pdf` 解析。**11-10 中央补助资金办法正文区为空壳且无 pdfUrl，仅有门户 col43370 文字解读。**
- **湖北**：`zfcxjst.hubei.gov.cn` 仍 DNS 000，只用 `zjt.hubei.gov.cn`。
- **湖南**：通知公告列表页为 `top.location.replace()` 跳转壳（110 B），**改走省级搜索 API** `http://api.hunan.gov.cn/search/common/search/12d27704986d4b7cb6e8bf259a3f61ba`（POST，datas 参数同 list_all.js）。
- **广州**：本期**恢复 200**（此前 WAF 420），部门文件栏 `/zwgk/xxgkml/bmwj/qtwj/` 最新 03-11。
- **深圳**：本期 https **200 可达**（上期全线 502）。
- **东莞**：gkmlpt 为 Vue 渲染，但已破 **JSONP 通道 `postmeta/g/795_1.js`／`796_1.js`**（取回 100 条），不再是盲区。
- **沈阳／大连**：`zjj.shenyang.gov.cn`、`zjj.dl.gov.cn`、`zfcxjw.shenyang.gov.cn`、`jsj.dl.gov.cn`、`zfcxjsw.dl.gov.cn` 全部 DNS 000；两市门户 `www.shenyang.gov.cn`／`www.dl.gov.cn` 200 但无住建局栏目直链 → 两市仍为盲区。
- **河北**：列表与详情全 412（curl 与 Playwright 真实 Chromium 均 412），仅首页内联栏可读，持续按「未获取来源」记录。
- **甘肃**：412 持续不可达。

### 2026-11-23 期新增／修正（第 87 期实测）

> **本期教训（经复盘更正，务必按更正版执行）**：初版归因为「滚动 24 小时造成 10 小时盲区」，**该结论错误，已作废**。实际情况：5 条补位件（南宁 438号 与联合抽查、银川质量与巡查整改、佛山租赁通报）挂网于 **11-20 16:39—17:28**，**落在第 85 期（11-21）窗口「11-20 00:00 — 11-21 07:30」之内**——窗口并未失覆盖，是**筛选漏采**：同批 6 件中第 85 期只采到北京 555号，其余 5 件因属「范围外城市兜底」组、当期该组未覆盖到位而遗漏。**责任期次是第 85 期，不是第 86 期。**
>
> **★ 判重已由「人工记忆」改为「脚本门禁」（2026-11-23 上线）。** 新增 `history/verify_brief.py`，在每次 push 前强制运行：`python3 history/verify_brief.py --file 住建动态简报_YYYY-MM-DD.html`，**退出码非 0 不得发布**。它把本期条目与全部历史期次按「文号细键（含机关代字）→标题指纹→文号粗键＋标题相似度」三级比对，同时校验页头统计一致性、条目编号、div 平衡、`tracking.json` 重复建档。**任何「回溯补位／疑似漏采」件仍须以文号在历史 `ititle` 中留痕，脚本即该留痕的强制形式。**
>
> **★ 最严重教训——判重失效（已于第 87 期定稿前修正）。** 第 87 期初稿把北京 京建发〔2026〕555号 当作「漏采补位」再次收录并标【首次出现】，**实为第 85 期已作为第 2 条完整收录的第 2 次进正文**。失误链条：①只对河南 豫建科〔2026〕168号 做精确文号比对并剔除，**同批其余 5 件未做文号级比对**；②用「11-20 下午挂网＝第 86 期盲区」的**整体推断替代逐条检索**；③子代理「北京 555号 可能漏采」提示被**直接采信**。**铁律（必须执行）：任何「回溯补位／疑似漏采」件入正文前，必须以文号＋标题在全部历史简报的 `<div class="ititle">` 中做精确检索并留痕；子代理的漏采提示一律视为「待核线索」，不得直接采信。** 同时：`tracking.json` 建档前必须先查是否已有同文件主题（本期曾重复建档，已回滚）。窗口口径仍建议「按发布日期倒查 3 个自然日」，理由是覆盖面而非本期根因。

- **杭州**：`cxjw.hangzhou.gov.cn` **栏目页已变为空壳页（10.5 KB）**，「首页 title 内联可直接抓 art 链接」的旧结论**作废**；改调 JPAAS：webId=3232、tplSetId=zSjHGhwwTGtHWwuV6OwMD、tagId=**国务院List**、pageId=1692623，条目正则 `exchange_content_item_time`。`fgj.hangzhou.gov.cn` 房产交易栏 `col1229265248` 仍是 `location.href` 回首页壳页（1.8 KB）。
- **宁波**：条目结构为 `<a class="label-text">` ＋ `<div class="time">`（**与杭州 `<li>` 结构不同**）；本期 `totalRecord` 非 0，接口正常（上期「恒返 0」为间歇）。
- **上海**：`/zdgk/index.html` **单页 10 条常为同日批量发布**，判零新增必须并读 `index_2.html`（第 2 页），否则会误判「全站最新＝11-13」。
- **深圳**：政策法规栏是**表格**结构（`td.t3` 日期 ＋ `td.wh.t4` 文号），**不是** `<li><span>YY-MM-DD</span>`；`/xxgk/tzgg/` 实测 **302 回首页镜像**，真实通知列表未暴露。
- **山东**：`search.jsp` 返回「共 1980 条」却**无任何条目行**（十种参数组合均如此），该接口**账面可用、实际不可用**；https 持续 502、http 200（首页 `Maketime` 11-23 01:40，说明站点在运行）。
- **江苏**：xxgk 接口各 infotypeId **全部返回「共 0 条」**，须**留空** infotypeId 才返回全站 1866 条（无法按栏目切分）。
- **安徽**：`/site/label/8888` **只传 catId 会恒返「系统繁忙」（31 B）**；须按页面 `action=list` 的**全参数**（含 `catIds`、`file=/jh4/zjt/xxgk/publicInfoList_newest2022`）调用；栏目树在 `/6804621/6991.js`。
- **江西**：`-articleList.json` 已 **404**；改读列表页 HTML 内嵌 **`var articleList`**（可取文号与 pubDate）。
- **湖南**：栏目目录 403；首页「页面生成时间」可作零新增佐证（本期 11-21 13:47:55）。
- **四川**：`tonggao/`、`gongshitg/` 目录 **403**，`c101416` 等栏目已 404；可读列表为 `c101428/article_list.shtml`（分页 `_2`）。
- **河北**：https 首页 **200 可读**（http 302→https），但**栏目与详情仍全 412**；首页内联仅能作「有无新增」定性判断，**任何河北条目须详情可读方可入简报**。
- **黑龙江**：须用 `/zfcxjst/c114764/public_list.shtml`，直接 `/c114764/` 返 403。
- **山西**：实域 `zjt.shanxi.gov.cn`（任务书 `zjj.*` 为 NXDOMAIN）。
- **内蒙古**：`/zwgk/zcwj/` 404，改 `/zwgk/zcfg/`。
- **南宁**：`zjj.nanning.gov.cn` 政策文件栏 `/xxgk/fdzdgknr/zcwjcx/` 可读（详情页 `<title>` 带栏目前后缀，标题比对须去尾缀）；市场管理栏 `/dtzx/tzgg/scgl_37653/`。
- **银川**：子站 `zjj.yinchuan.gov.cn` 不可达；改**银川市政府门户** `www.yinchuan.gov.cn` 住建局信息公开（`/xxgk/bmxxgkml/szjj_2202/xxgkml_2205/bmqtwj_2213/`），**页面同时有「成文日期」与「发布日期」两个字段，须双记**（本期巡查整改通知成文 11-16、挂网 11-20）。
- **佛山**：`fszj.foshan.gov.cn/zwgk/txgg/content/post_*.html`，`<title>` 仅站名，标题在 `<meta ArticleTitle>`（**含 `<br/>` 需清理**）。
- **北京**：规范性文件栏 `/bjjs/xxgk/zcwj2024/gfxwj40/xxyx/`；**详情页 `_yfx_pubtime` 为挂网日、正文落款为成文日**，两者常差 2 日；`<meta PubDate>` 只到日。
- **烟台**：**站内检索 `jsearch/search.do` 关键词不生效**（返回全站信息流，「保租」命中 0 次），**不可作为任何结论的证据**（第 2 期确认）；必须走栏目接口。门户 col43171 接口 `paramJson` 须紧凑 JSON。
- **雅安／泰州**：泰州住建局真实域名 **`jsj.taizhou.gov.cn`**（200，站点标题含「住房和城乡建设」），**`zjj.taizhou.gov.cn` 为市政府**——两者易混，务必核站点标题。
- **domains 陷阱补记**：无锡 `zjj.wuxi.gov.cn`＝民族宗教事务局；扬州、聊城 `zjj.*` 亦非住建局；台州与泰州同 `zjj.` 前缀易混。

### 2026-11-24 期新增／修正（第 88 期实测）

- **住建部：JPAAS 文件库接口存在索引滞后（★重要）**。本期首页 `<meta MakeTime>` 已由 11-21 00:01:12 重建为 **2026-11-23 19:14:53**，但政策文件库接口（pageId=`vhiC3JxmPC8o7Lqg4Jw0E`）最新仍停 11-19；首页「政策发布」栏内联的 11-23 18:30 燃气执法案例通知，接口以 pageSize=10／30 两种参数均未返回。**判零新增须「接口＋首页内联＋详情页 PubDate」三读，不能只看接口最新日期。**
  - 补：首页内联可正则提取 5 类政策性文件直链（`/gongkai/zc/wjk/art/...`），逐条读 `<meta PubDate>` 即可确认是否在窗口内（本期 4 条首页高亮政策件 PubDate 分别为 11-11、10-23、10-26、10-15，均在窗口外）。
  - 征求意向栏 `/gongkai/fdzdgknr/zqyj/` 列表显示的是**截止日期**（12-15），不是发布日期，勿误判为新件。
- **深圳**：`zjj.sz.gov.cn/xxgk/tzgg/content/post_*.html` 详情页 `<meta ArticleTitle>`／`<meta PubDate>`（精确到分钟）可读；清单页 `index_1.html` 仍 404，首页默认列表约 21 条。政策法规栏为表格结构（`td.t3` 日期＋`td.wh.t4` 文号）。
- **佛山**：`fszj.foshan.gov.cn/zwgk/zcwj/jsgc/content/post_*.html` 为「部门规范性文件」栏（废止类通知在此，非 `/zwgk/txgg/`）；`<meta ArticleTitle>` 含 `<br/>` 需清理；`<title>` 仅站名。
- **中山**：`jsj.zs.gov.cn/zwgk/gggs/content/post_*.html`，`<meta ArticleTitle>`／`PubDate` 可读；文号在正文首行「文号：中建通〔2026〕98号」，`<title>` 仅站名。
- **贵州**：`zfcxjst.guizhou.gov.cn/zwgk/zcwj/zxwj/<yyyymm>/t<id>.html` 正文常仅一段「现印发给你们」，**制度条款在附件 docx**（`./P0<id>.docx` 相对路径）；可用 `zipfile` 读 `word/document.xml` 去标签取全文。
- **宁波**：「其他文件」栏 col1229325543 的 `<meta PubDate>` 可能与列表日期差 1 日（甬建发42号列表 11-20、PubDate 11-19 15:36），**以 PubDate 为准判窗口**。
- **上海**：`/zdgk/index.html` URL 中的 `20261123` 是**挂网路径月份**，非发文日；实例「延长《上海市建设工程定额管理实施细则》有效期」（沪建标定〔2026〕40号）`<meta PubDate>` 实为 **2026-02-02**。判窗口必须读 PubDate。
- **陕西**：`zfcxjst.shaanxi.gov.cn` 已 **NXDOMAIN**，实域迁至 **`js.shaanxi.gov.cn`**（200 可读）。
- **山东**：`search.jsp` 本期恢复可用（空 infotypeId 返回 6567 条），与此前「共 0 条」记载相反 → 标记为**间歇可用，仍需并读静态栏**。
- **北京**：`bjjs.beijing.gov.cn` 本期 000，改用 **`zjw.beijing.gov.cn`**。
- **四川**：`c101428/article_list.shtml` 最新 11-23（川建标函〔2026〕1190号 5 项地方标准），`_2` 分页为 10-21；`tonggao/`、`gongshitg/` 仍 403。
- **河北**：https 首页 200，栏目与详情**仍全 412**（本期再次证实）。
- **辽宁**：`/zjt/zmhd94/yjzj/<id>/index.shtml` 意见征集页「发布时间：2026年11月23日」可读，但**制度内容全在 doc 附件**、正文无量化指标。
- **湖南**：省级搜索 API 可用，窗口内仅 1 条（职称评审公示）；`tzgg2zhyw` 目录 403。
- **广西**：`zjt.gxzf.gov.cn/zfxxgk/fdzdgknr/yjzj1/t<id>.shtml`「意见征集」栏可直读（**用 http**），含 PubDate 到分钟；法规文件栏仍为 Vue 壳页。
- **烟台**：局站政策法规 col22907 全量 59 条、门户部门文件 col99956 全量 99 条，可一次枚举判窗口；`jsearch` 关键词不生效复验确认（第 3 次）。烟建建管〔2026〕15号 详情页 404，正文以局站 09-10 版为准。

### 2026-11-25 期新增／修正（第 89 期实测）

- **住建部**：首页 `<meta MakeTime>` 由 11-23 19:14:53 重建为 **2026-11-24 17:07:33**；文件库接口 pageId=`vhiC3JxmPC8o7Lqg4Jw0E` 当次可正常返回最新条目（含 11-24 17:01 挂网的 建办科函〔2026〕271号），**与 11-24 期「接口索引滞后」不同，本期接口与首页同步** → 该故障为间歇性，仍需「接口＋首页内联＋PubDate」三读。文件库附件（docx）下载接口 `/api-gateway/jpaas-web-server/front/document/download?fileUrl=…` 需带 Referer 且 `-L` 跟随，可直接 `zipfile` 解包读 `word/document.xml`。
- **山东**：https 仍 502、http 200 可用；**通知公告详情页无 `<meta PubDate>`**，发布时间取正文「发布日期:YYYY-MM-DD HH:MM」；`art_102884_*` 为通知公告条目路径。
- **广州**：`zfcj.gz.gov.cn/zjdt/zjxw/`（住建新闻）会发布**政策通报**（如「卖旧买新」政策优化），有量化数据但**无正式规范性文件同步挂网**——可作来源，但须在条目内标注「文号待核、正式文件未见挂网」，不得默认其为规范性文件。
- **浙江**：`/col/col1229159357/`（房地产市场监管处）、`/col/col1229159361/`（建筑市场监管处）民意征集页可直读；**正文「发布时间」显示为 12 小时制（04:54），`<meta PubDate>` 为 16:54**，以 meta 为准；附件 .doc 可用 `olefile` 读 `WordDocument`（utf-16-le），.docx 用 `zipfile`。
- **广东**：本期 `zfcxjst.gd.gov.cn` 全站 200，`/xxgk/wjtz/` 正常；详情页「成文日期」与挂网时间双列（196号 成文 11-13／挂网 11-23，201号 成文 11-20／挂网 11-24），**判窗口用挂网时间**；附件 PDF 可直接 `pdftotext`。
- **海南**：质量安全栏详情 `<meta PubDate>` 到秒（227号 16:54:37），**正文落款 11-20 早于挂网 4 天**，须双记。
- **河南**：`hnjs.henan.gov.cn/2026/11-24/<id>.html` 详情页 http 会 301 → 须 `-L` 跟跳到 https；`<meta PubDate>` 带毫秒（…:56.0）。
- **宁夏**：`jst.nx.gov.cn` 存在 **URL 节点日（11-23）≠ `<meta PubDate>`（11-19）** 的补挂情形（本期两条消防／分包通知），**一律以 PubDate 判窗口**，URL 日期不可作依据。
- **江苏**：xxgk `search.jsp` 留空 infotypeId 返回全站（约 1867 条），可按日期倒序取最新；11-24 条目为「技术中心申报推荐名单」（名单公示类，剔除）。
- **安徽**：`dohurd.ah.gov.cn/wjgk/tzgg/index.html` 静态列表含日期，可直读（本期 11-23／11-24 均为注册、职称公示）。
- **四川**：`c101428/article_list.shtml` 首条 11-23（排水管道标准，市政口径剔除），窗口内零新增。
- **湖北**：`/zfxxgk/zc/qtzdgkwj/zcwj.json` 最新 PUBDATE 11-19，条目数未变。
- **武汉**：`zcfg.json` 110 条、字节数 86,533，与上期完全一致（MD5 43055646…），可作「零新增」硬证据；`/zwdt/zgdt/`（住更动态）为本次新发现的补充栏目，内容多为媒体转载，按来源铁律不采。
- **烟台**：局站政策法规 col22907 最新仍为 11-16（第二批高品质住宅 27号）；门户 col99956 11-24 为市民政局地名文化遗产（非住建）。~~**绿建 烟建节科〔2023〕2号 有效期更正为 2026-12-14**（原文第三十三条：2023-12-15 施行、至 2026-12-14）~~ **该「12-14」记载已于第 90 期证伪，见下「2026-11-26 期新增／修正」，以 2026-12-09 为准**；物业信用 13号 空窗按 2025-06-30 起算为 **513 天**。

### 2026-11-26 期新增／修正（第 90 期实测）

> **★ 必读：住建部全站 `<meta PubDate>` 于 2026-11-25 16:57—17:54 被批量改写（全站重新静态化）。** 实证：发文 11-03《河流流量测验标准》、09-01《「好房子」第二批》、09-03《废止部分文件公告》等旧文，`<meta PubDate>` 现均显示 `2026-11-25 17:5x`；仅 09-04《公积金基础数据标准》保留原始 09-04。**→ 即日起住建部「窗口内新增」不得再以 `<meta PubDate>` 单独判定**，须改用「政策发布栏 date-info（挂网日）」＋「文件库表格发文日期」＋历史简报比对三读；其余站点暂未见同类现象，但每次运行应先抽 1—2 条旧文核 `PubDate` 是否被改写。

- **烟台（★口径更正）**：绿建 **烟建节科〔2023〕2号** 原文第三十三条逐字为「**本办法自2023年12月10日起施行，有效期至2026年12月09日**」（[原文](https://www.yantai.gov.cn/art/2023/11/15/art_99956_74949.html)）。**此前「12-14／12-15 施行」的记法查无依据，已作废；全部期次、台账、对比一律按 2026-12-09**。该件未列入 Q3 部门 18 件，属「库标有效、目录未列」。另：Q3 目录「库标有效未列目录」本期实测只确认 **2 件**（绿建 2号、物业信用 13号），第 3 件未获新增确认。
- **江西（通道提速，首选）**：栏目目录直链 `/jxszfhcxjst/{wjtz,gsgg}/` 恒 **403（openresty）**，但 `/{栏目}/{栏目}-articleList.json` **全部 200 可直读**（`wjtz／gsgg／flfgg／gfxwj／dczj／zcfg100／zcjd` 均实测），字段 `title / pubDate / urls.pc`。**优于读列表页内嵌 `var articleList`**（`-articleList.json` 曾在 11-23 期记 404，本期恢复，属间歇）。
- **湖南**：省级搜索 API 的 `publishedTime` 为毫秒时间戳且**带 8 小时偏移（UTC 口径）**——本期搜索显示 11-25 02:55，详情 `<meta PubDate>` 实为 **11-25 10:56**，**必须回详情判窗口**。`tzgg2zhyw` 目录仍 403。
- **四川**：`/scjst/c101429/article_list.shtml`（通告）为**可读静态列表、日期内联**，是该站唯一稳定通道（`c101428` 亦可读；`tonggao/`、`gongshitg/` 仍 403）。
- **青岛（TRS 正则修正）**：条目在 `<li trs-attr="chip">` 内**多包一层 div**，旧正则 `div_list_li_width_right'>[YYYY-MM-DD]` 会漏匹配 → 改用松匹配 `\[(\d{4}-\d{2}-\d{2})\]`。详情页**无 `<meta PubDate>`**，发布时间取列表日＋正文落款；https(443) 超时、http 200。
- **济南**：JCMS 必带 `paramJson={"pageNo":1,"pageSize":30}`（紧凑 JSON）＋`verify=False`；pageSize 小于 30 时，11-25 当日新件会被置顶旧文挤出视野。
- **东莞**：`zjj.dg.gov.cn/gkmlpt/api/all/796?page=1&sid=1` **直出 JSON**（本期起可用，替代此前 `postmeta/g/795_1.js` JSONP）；详情页 `<title>` 仅栏名，标题在 `<h1>`（**无 `<meta ArticleTitle>`**），核对标题须读 `h1`。
- **深圳**：首页与 `/xxgk/tzgg/` **首探常 502，重试 3 次即 200**（间歇性，不必记为不可达）。
- **山东**：https 仍 502、http 200；`search.jsp` 本期需 **POST（jdid=14）** 才返回条目，GET 无条目（与 11-24「GET 可用」相反 → 记为间歇，两种都试）。
- **北京**：「列表 11-25／详情 PubDate 实为 07-16」陷阱本期第二次证实（建筑垃圾再生产品通知，京建发〔2019〕148号 旧文重挂）。
- **台州／泰州**：`zjj.taizhou.gov.cn` 实为**泰州市政府**门户（本期再次证实），泰州住建真域 `jsj.taizhou.gov.cn`。
- **温州**：`zjj.wenzhou.gov.cn/col/col1229206191/` 列表可直接读，条目 `art/2026/art_*.html`，征意与名单类均在此栏。
- **山西**：`zjt.shanxi.gov.cn/zwgk/zqyj/` 征意栏可直读；页面「发表日期」可能比附件生成时间早 1 日（本期 11-24／11-25 10:38），按挂网口径记。
- **云南**：`zfcxjst.yn.gov.cn` 正文偶为**扫描件图片（8 页）**，须逐页目视核读；页面 gzip 未声明 Content-Encoding 的旧问题仍在。
- **南京**：`fcj.nanjing.gov.cn` 须带完整浏览器头；详情页 `<meta ArticleTitle>` 与标题一致，可作校验锚点。
- **武汉**：`zcfg.json` 条数（110）与最新成文日（10-12）未变，但**字节数／MD5 会因既有条目字段微调而变化**（本期 86,533→86,608、MD5 变）→ **「零新增」硬证据只能用「条数＋最新日期」，不能用 MD5**。

### 2026-11-27 期新增／修正（第 91 期实测）

- **住建部**：全站 `<meta PubDate>` 批量改写**第 2 期证实**（抽查 09-21 河流流量测验标准、11-09 高处坠落 建安办函〔2026〕44号、11-18 辽宁造价电子证照 建办厅函〔2026〕273号，PubDate 现均为 11-25 17:5x）→ **窗口判定只用「政策发布栏挂网日＋文件库发文日期＋正文发布时间」**。首页 `MakeTime` 本期 11-26 19:51:53（与 11-26 19:51 挂网的工信部转载件对应）。**工作动态 pageId=`919e942639b5477d96e4c97471c61d9f` 的 tagId 须用「栏目-list」，用「内容1」返回空模板**；政策发布 pageId=`8soTiiRMg3k87m5e2CQit`。文件库 pageId=`vhiC3JxmPC8o7Lqg4Jw0E` 第 3 页可回溯到 11-04（90 条）。征求意见栏列表显示**截止日期**，勿当发布日。
- **杭州（★重要）**：`cxjw.hangzhou.gov.cn` 征意页 `jpaas-jsurvey-web-server/front/dczj/showJsurveys.do?formId=…` **裸 curl 返回 403**，**带浏览器 UA 后 200**（本期实测）。征意页尾部有「发布时间：YYYY-MM-DD／截止时间：YYYY-MM-DD」两字段可直接读，落款为委名＋日期，无分钟。意见征集栏 `col1229800811` 的 index 为 JS 壳页，须从 JPAAS 列表取 `formId`。
- **东莞**：`zjj.dg.gov.cn/.../content/post_*.html` **http 访问返回 301，须 `-L` 跟跳**；详情标题在 `<h1>`（无 ArticleTitle），`<meta PubDate>` 精确到秒（本期 11-26 11:20:18）；`gkmlpt/api/all/796?page=1&sid=1` 直出 JSON，**真实地址在 `post_url` 字段**（旧 `4/<id>/post_` 格式 404）。
- **佛山**：`fszj.foshan.gov.cn/zwgk/txgg/content/post_*.html`，`<title>` 仅站名，标题在 `<meta ArticleTitle>`（**含 `<br/>` 需清理**）；`<meta PubDate>` 与正文「发布时间」同值，正文落款常早 1 日。
- **杭州（续）**：`fgj.hangzhou.gov.cn` JPAAS webId=3107、tplSetId=tequEn2sVguRAoeaDLIw0（通知公告 list／法规 list）。
- **广州**：部门文件真实通道为 `/gkmlpt/api/all/1090?page=1&sid=1`（JSON），规范性文件 1089；公文库详情页同时有「成文日期」与「发布日期」两字段（705号 成文 11-20／发布 11-24），**判窗口用发布日期**。
- **山东**：https 仍 502、http 200；`search.jsp` 本期 **POST（jdid=14、divid=div160091、infotypeId=SD02，共 1655 条）可用**；通知公告详情正文有「发布日期:YYYY-MM-DD HH:MM」；规范性文件 SD020205 最新 06-25、政策解读 SD02020701 最新 11-23。
- **福建**：旧域 `zfcxjst.fujian.gov.cn` 本期 **NXDOMAIN**，实域 **`zjt.fujian.gov.cn`**（`/xxgk/zxwj/`、`/xxgk/tzgg/` 最新均 11-17）。
- **江苏**：省级列表 200（全文 1869 条），**详情页无完整浏览器头＋Referer 返回 403**；已由南京 `fcj.nanjing.gov.cn`、南通 `zj.nantong.gov.cn`、苏州 `zfcjj.suzhou.gov.cn` 三市兜底（苏州详情同样须 UA＋Referer，发布日期在「【发布日期 ：…】」字段）。
- **湖北**：`gfxwj/zcwj.json` 已 **404**，由 `qtzdgkwj/zcwj.json`（1579 条）覆盖。
- **上海**：`zjw.sh.gov.cn/zdgk/index.html` 须并读 `index_2.html`；本期两页 20 条中 10 条同日批量（meta PubDate 为 2026-02-02 旧文重挂），**从第 3 条起即到 11-05**。`fgj.sh.gov.cn` 主动公开 6 子栏最新 11-18（沪房物业〔2026〕162号）。
- **武汉**：`zcfg.json` 110 条、86,608B、最新 DOCRELTIME 2026-10-12；「零新增」硬证据只用「条数＋最新日期」。`/zwdt/zgdt/` 住更动态最新 11-23。政策解读栏 11-25 挂网两条旧稿（PubDate 07-18／08-02，ContentSource 为「武汉发布」「长江日报」）。
- **烟台（★接口变化）**：局站 col22907 **首调带 `paramJson` 返回「参数不合法！」**，须严格用页面原始参数（`parseType=bulidstatic&webId=179&tplSetId=GC2egDexn2qAbtVty6wAZ&pageType=column&tagId=当前栏目list&editType=null&pageId=<纯数字>`）；列表日期类名为 **`span.fr`**（非 `f_right`）。门户 col99956／99959／99961／11795／43171 的 JPAAS 返回条目**不带日期**，须逐条读详情 `<meta PubDate>`。CMS `class="yxx" title` 可读完整有效性表述（如绿建 2号「自 2023-12-10 施行、有效期至 2026-12-09」），`class="sxrq" title` 为毫秒时间戳；但 13号 等未按届满日刷新，**不可单独采信**。
- **烟台（口径）**：门户部门文件栏窗口内出现**住房公积金中心**公文（烟住〔2026〕31／33／34号，成文 9 月、11-25 集中挂网）→ **属住房公积金类，按本简报筛选规则明确排除**，不因「挂网在住建栏目」而收录；如需留痕，只在台账段说明。
- **判重铁律补例（2026-11-27）**：本期两例对照——①**苏州 苏州建函设〔2026〕202号**：11-24 挂网，第 90 期**已明判剔除**（年度行政检查工作安排），本期 G 组重新上报时**维持原判、不因新发现即反转**；②**湖南挂证通报**：第 90 期**已明判剔除**（个案查处），本期复核后**改判收录**，理由是内含可复用治理机制。→ **判重不仅要比「是否收录过」，还要比「是否已判过、判的理由是否仍成立」**；改判必须写明理由与新证据。

### 2026-11-29 期新增／修正（第 93 期实测）

> **本期为周日窗口，全国住建系统零新增**（住建部 MakeTime 停 11-27 16:44:10；山东 11-28 09:40、江苏 ≤11-26 13:12、广州 17:01、烟台门户 11-28 01:30 均在运行）。**判重新增一条原则（重要）**：对「目录／通告／名单」类文件，**剔除前必须打开正文核读有无强制条款或分层规则，不能仅凭标题体例定性**——本期两例改判（深圳建筑废弃物产品目录、深圳人才配租保租房通告）均因「看标题像名单、看正文是规则」，第 92 期原判被推翻。

- **青岛**：`sjw.qingdao.gov.cn/cxjsj1/cxjsj35` 直访返 **301（162 B）**，须 **`-L` 跟跳**至尾带 `/` 方得 200 内联列表（旧记「直连 200」作废）；详情无 `ArticleTitle`/`PubDate`，标题取页面 `h1`／正文首行，时间在标题下方一行（如「2026-11-27」）。
- **南通**：`/ntsfgj/bmwj/`（尾斜杠）**403**，须用 **`/ntsfgj/bmwj/bmwj.html`**（zcwj／gggs／bmdt 同构 `.html`）；列表 `<li><a href="…content/…html">标题</a><span>YYYY-MM-DD</span></li>`。
- **温州**：`col1229206191` 需 https ＋ JPAAS（webId=2627、tplSetId=y3Samn0uBbhgFxBWWb0G3、tagId=「栏目页_列表」、pageId=1229206191）；`http` 首探 301。
- **广西**：`/zfxxgk/fdzdgknr/yjzj1/t<id>.shtml` 详情页正文在页面主体、`meta PubDate` 到分钟；**二次征意／意见征集类正文含全文附件，可直接核读条款**（本期 28387039 正文含《意见》全文）。
- **宁波**：`zjw.ningbo.gov.cn/col/col1229322076/art/2026/art_*.html` 详情页**同页渲染两份内容（易重复）**，标题取 `<title>`，发布日期在「发布日期:YYYY-MM-DD HH:MM」字段；正文标题**不含发文机关前缀**，核标题一致性时勿按「机关名＋标题」比对。
- **山东**：`search.jsp` 本期 **infotypeId 须留空**（SD1002 返「共 0 条」、SD02 仅返政策解读栏），留空返 6 577 条。
- **深圳**：详情页首探 502、重试 2—3 次即 200（间歇），`<meta ArticleTitle>`／`PubDate` 可读。
- **北京**：规范性文件栏直链 `index.html` **404**，须 `index.shtml`。
- **上海**：`/zcwj/index.html` 为 307 B 壳页，改读 `/zdgk/`（含 index_2）＋`/gfxwj/`＋`/jsgl/`。
- **新不可达**：成都 412、泰州 `jsj.taizhou.gov.cn` 502、日照 502；金华／嘉兴／汕头／徐州／盐城／连云港／淮安／泉州／漳州／淄博／德州／湘潭 等 `zjj.*` 均 000。

### 2026-11-28 期新增／修正（第 92 期实测）

> **住建部 `<meta PubDate>` 批量改写第 3 期证实**：抽查《河流流量测验标准》（PubDate 11-25 17:54，正文「发布时间」实为 11-03 14:17:21）、城市更新经验清单第五批（PubDate 11-25 17:40，正文 11-24 17:01:38）。**结论：正文「发布时间」字段未被改写，可作挂网锚点**；本期 10 项标准 16:23—16:43 挂网，其 PubDate 恰等于全站重建时刻 16:44，若单看 PubDate 会与「重建」混淆。

- **住建部栏目 pageId 补全**（本期实测均可用）：政策发布 `8soTiiRMg3k87m5e2CQit`、工作动态 `919e942639b5477d96e4c97471c61d9f`（tagId 用「栏目-list」）、文件库 `vhiC3JxmPC8o7Lqg4Jw0E`、标准公告 `Y53uSscFTKvrbHxaF9Cvp`、标准征求 `Pgf4Z2WE0oiRbuRzvrIVA`（列表显示**截止日期**）、规章库 `DDOs7kRcD3aqX6vDea1GY`、规范性文件库 `CddoJMk2fUTffhM06m29m`、政策解读 `42de1cef4327490da16ba47e333f6bb0`。`/gongkai/zc/tzgg/`、`/xinwen/tzgg/`、`/gongkai/fdzdgknr/tzgg/` **均 404**（不设独立通知公告栏，公文并入文件库），勿再尝试。
- **青岛（两条修正）**：①**https 本期 200**（历史多为 443 超时），http 首探 30 s 超时时**放宽到 60 s 即 200**；②详情页**无 `PubDate`、无 `ArticleTitle`**，但正文含「发布时间：YYYY-MM-DD HH:MM」可直接取（本期 16:32）。`DocRelTime` 时有时无，不可依赖。
- **苏州**：栏目真实路径为 **`nav_list.shtml`**——`/szszjj/tzgg/`（目录）会 302 回首页，须用 `/szszjj/tzgg/nav_list.shtml`、`/szszjj/zxgx/nav_list.shtml`、`/szszjj/gzdt/nav_list.shtml`、`/szszjj/zcfg1/nav_list_zcfgfl.shtml`。**政策法规栏本期不再空壳**（15 条静态内联）。部门文件走门户为 JS 渲染，无内联条目。
- **广州**：`gkmlpt` JSON 的 `date` 是**入库时间**，不等于发布日期（本期 725号 JSON 11-26 17:54、详情「发布日期」11-27、「成文日期」11-26）→ **必须开详情读双字段**，否则会把 11-27 挂网件误判为窗口外。
- **杭州**：cxjw **规范性文件栏可用 JPAAS**：pageId=`1229486199`、tagId=**「当前栏目文章list」**（是「文章」不是「列表」），条目 ` <li><a title><i>2026- 07- 13</i></li>`（日期被 `<i>` 拆三段，正则须容忍空白）。
- **上海**：`/zdgk/index.html` 列表已**直接给出「发布日期」字段**，可与详情 `PubDate` 交叉验证；仍只有 2 页 20 条，**必须并读 `index_2.html`**。URL 月份 / 02-02 发布日期错位陷阱本期再现（沪建标定〔2026〕40号）。
- **贵州**：政策文件类**也挂在公告公示栏** `/xwzx/gggs/qt/`（本期消防专章指南在此，不在 `/zwgk/zcwj/`），两栏须并读。
- **天津**：决策意见征集栏 `/hdjl_70/jcyjzj/` 可直读；详情页 `<title>` 含标题，但 **`<h1>` 是正文小标题**（本期为「一、重点任务」），**不可用 h1 核标题**；页面时间戳形如 `2026-11-25 15:32:11`，另有截止时间字段。通知公告页仍为内联全量数组（约 1738 条）。
- **南通**：`zj.nantong.gov.cn/ntsfgj/bmwj/` 部门文件栏可读，`<meta PubDate>` 精确到秒，页面同时有「成文日期」「发布日期」，**判窗口用发布日期**。
- **湖北**：`qtzdgkwj/zcwj.json` 本期 1580 条（上期 1579）；JSON `PUBDATE` 与详情 `<meta PubDate>` **相差 10 分钟**（16:00 vs 16:10），以详情为准。
- **广西**：意见征集 `/zfxxgk/fdzdgknr/yjzj1/t<id>.shtml` 可读（**http**），`<meta PubDate>` 到分钟；法规文件栏仍 Vue 壳页。
- **海南／内蒙古（域名更正）**：`zfcxjst.hainan.gov.cn`、`zfcxjst.nmg.gov.cn` 本期 **DNS 不解析** → 分别改 **`zjt.hainan.gov.cn`**、**`zjt.nmg.gov.cn`**（后者 `/zwgk/tzgg/` 可读、`/zwgk/zcwj/` 404）。
- **温州**：`zjj.wenzhou.gov.cn/col/col1229206191/` 本期为 **8.6 KB JS 壳页**，「列表可直接读」旧结论**作废**，需走 JPAAS。
- **域名陷阱新增确认**：**扬州 `zjj.yangzhou.gov.cn`＝扬州市民族宗教事务局**（新增）；无锡同为民族宗教事务局；泰州 `zjj.*` 为市政府（真域 `jsj.taizhou.gov.cn`）——本期第三次证实。
- **本期新发现不可达**：长沙 `szjw.changsha.gov.cn` **502**、合肥 `cxjsj.hefei.gov.cn` **521**、郑州 `zjj.zhengzhou.gov.cn` **DNS 000**。
- **烟台（条数与活证）**：col22907＝61 条、col22894＝58 条、col22904＝814 条、col22908＝44 条、门户 col99956＝1 075 条（解析 1 057）；局站首页 MakeTime **2026-11-27 17:03:24**、门户 **2026-11-28 01:30:40**——可作「零新增非采集失败」的硬证据。

### 2026-11-30 期新增／修正（第 94 期实测）

> **本期为周日窗口，全国住建系统窗口内仅 1 条挂网件**（广东省厅 11-29 09:35）。判零新增的五项硬证据写法可复用：住建部 `MakeTime` 逐字对比（本期与上期同为 11-27 16:44:10，连续 3 天未重建）＋省级栏目最新正文日期＋`search.jsp`／JSON 总条数未变＋武汉 `zcfg.json` 条数＋烟台 8 栏目条数逐一对表。

- **★ 广东省厅新增常规巡检栏：`/xwzx/zxdt/`（最新动态）**。该栏为**独立内容源**，与政策文件栏 `/xxgk/wjtz/`、公示栏 `/xxgk/gsgg/` **不同步**——本期 11-29 09:35 的城市更新业务稿只出现在新闻栏，政策栏最新仍为 11-24。**只读政策栏会误判「广东零新增」**。列表页无内联日期（条目为 `post_<id>.html` 且首图以 JS 输出），须逐条开详情读 `<meta ArticleTitle>`／`<meta PubDate>`（精确到分钟）。
- **山东**：站点**夜间静态化**（首页 `Maketime` 11-30 01:40:08）**不等于当日新增**，须以栏目最新条目为准（本期各栏止 11-26）。https 仍 502、http 200 可用；`search.jsp` 本期 POST（jdid=14、divid=div160091、**infotypeId 留空**）返 6 577 条。
- **住建部**：`MakeTime` 三个自然日未重建（11-27 16:44:10）即为「全站无新增」的强证据，可省 5—8 次请求；抽查再次证实 `<meta PubDate>` 改写（《城市更新可复制经验做法清单（第五批）》PubDate 11-25 17:40、正文「发布时间」11-24 17:01:38）。
- **域名归属修正（本期实测）**：**株洲 `zjj.zhuzhou.gov.cn` 可达**（旧记「DNS 无法解析」作废，退出盲区）；**福州 `zjj.fuzhou.gov.cn` 可达**（勿与省级 `zjt.fujian.gov.cn` 混用）；**嘉兴 `jsj.jiaxing.gov.cn` 可达**（旧记 000）；**蚌埠 `zjj.bengbu.gov.cn`、新乡 `zjj.xinxiang.gov.cn` 可达**。
- **保定**：首页已恢复 **200**（此前记 412），但 `/col/col1614/`、`/xxgk/tzgg/` 返回 **39 B 空体** → 仍属「首页可见、内容不可核」半盲区。
- **甘肃**：由长期 **412 转为 DNS 不解析（000）**，域名 `zfcxjst.gansu.gov.cn` 本期已不解析。
- **青海**：`/html/8/List.html` 两次重试均 **412**（`$_ts` 反爬，2.6 KB 壳页）。
- **襄阳**：连接成功但 **0 字节**（Empty reply）；台州、泉州、淄博、德州、洛阳、绵阳、宜宾、宜昌、湘潭、唐山、芜湖、沈阳、大连 DNS 000（沈阳、大连仍为盲区）。
- **上海**：`/gfxwj/` 出现「URL 月份 20261123／`PubDate` 实为 08-28」的**旧文重挂**（特殊消防设计专家评审办法），再次印证「URL 年月不可作发布依据」。
- **烟台**：`jsearch` 关键词失效第 4 次确认；保租房 28号 CMS 失效时间戳为 **2026-11-13 00:00**（早于文本 11-14 一天），**Q3 18 件目录仍列该件且未纠正**——说明 CMS 状态与目录发布两条链路不同步，判有效**一律以 `sxrq` 时间戳为准**；预制构件 24号 本期可直接从正文 `yxx` 读出「自 2023-12-13 起施行，有效期至 2026-12-12」，**不必再靠外部双源**。
- **武汉**：`zcfg.json` 110 条、最新 `DOCRELTIME` 2026-10-12（与上期同），10 个通道全 200；`/zwdt/zgdt/` 仍为媒体转载。
- **广东 WAF 复证**：详情页与列表页**不带浏览器 UA 直接 502**（带 UA 后连续 3 次均 200、字节一致），与历史「WAF 420」同源；判「不可达」前必须先带 UA 复测，否则会把可达站点误记为宕机。

### 2026-12-01 期新增／修正（第 95 期实测）

> **本期住建部全站重新静态化：`MakeTime` 由 11-27 16:44:10 推进至 2026-11-30 19:30:26。** 政策发布、工作动态、政策解读、规章库各栏最新仍止 11-26，唯**标准公告栏**11-30 出新（公告 151 号 16:12:22、154 号 12:53:15）。**`<meta PubDate>` 批量改写陷阱仍在，判窗口一律用详情页正文「发布时间」字段**（本期两件均未受改写影响，可正常读取）。

- **福州（新纳入常规巡检）** `zjj.fuzhou.gov.cn`：通知公告 `/zwgk/tzgg/` 列表**内联日期**，详情页 `<meta ArticleTitle>`／`<meta PubDate>` 可读（精确到分钟）。**附件多为 PDF 且可 `pdftotext -layout` 直读全文**（本期《福州市「好房子」设计技术指引（试行）》7.8 MB、5 篇，量化条款完整可核）。落款日期常早于挂网 3—20 天（指引落款 11-10、挂网 11-30），须双记。**旧记「厦门 `js.xm.gov.cn` DNS 失败」仍在，福州与厦门为不同站，勿混。**
- **浙江**：页面「发布时间」为 **12 小时制**（`PubDate` 19:43 显示为 07:43），**一律以 `<meta PubDate>` 为准**；「其他文件」栏 col1229129246 用 tagId=**「栏目列表list」**，JPAAS 正常。文号在详情页「文　号」字段（本期 浙建管函〔2026〕281号，子代理初报「无文号」有误，已按页面更正）。
- **天津**：决策意见征集栏 `/hdjl_70/jcyjzj/` 列表 `data-stime` 内联时间；**详情页无 `<meta ArticleTitle>`／`PubDate>`，页面「时间」字段（如 09:46）可用；`<h1>` 为正文小标题（本期为「一、实施范围」），不可用于核标题**。公告页含「公告／草案正文／背景介绍／公众意见采纳情况反馈」四个页签，正文在「草案正文」页签内、同页渲染。
- **黑龙江**：文件通知 `c114765`、公示公告 `c114764`，列表须 `/zfcxjst/c114765/public_list.shtml`；详情页「日期：YYYY-MM-DD HH:MM」可直接读（本期 15:12／15:52），无 `ArticleTitle`。文号在标题下方单独一行（如「〔2026〕2156号」，无机关代字）。
- **河南**：详情页 http 会 301 → 须 `-L` 到 https；`<meta PubDate>` 带毫秒（11:03:54.0）；正文与「政策解读」同页渲染，解读部分可作摘要校验的第二来源。
- **宁夏**：`<meta PubDate>` 与 URL 节点日一致（20261130／11-30 17:09），但**正文落款早 2 日**（11-28），须双记。公示公告栏 `/zwfw/gsgg/`。
- **台州 `zjj.taizhou.gov.cn`**：本期再次证实 SiteName 为「泰州市人民政府」，系市政府门户；泰州住建真域 `jsj.taizhou.gov.cn`。**判「住建局」前必须先读 SiteName。**
- **范围外三市复核**：佛山 `/zwgk/txgg/` 最新 11-25、部门规范性文件 `/zwgk/zcwj/jsgc/` 最新 11-23；东莞 `gkmlpt/api/all/796` post_count=6221，11-30 仅演练公告与职称征集；中山 `/zwgk/gggs/` 最新 11-27、部门规范性文件最新 08-07。
- **本期新确认不可达**：厦门 `js.xm.gov.cn`、常州 `zjj.changzhou.gov.cn`、绍兴 `sxjs.sx.gov.cn`、泉州 `zjj.quanzhou.gov.cn`、洛阳 `zjj.ly.gov.cn`、宜昌 `zjj.yichang.gov.cn`、绵阳 `zjj.mianyang.gov.cn`、大连 `zjj.dl.gov.cn`、唐山 `zjj.tangshan.gov.cn`、芜湖 `zjj.wuhu.gov.cn` 均 DNS 000；襄阳 `zjj.xiangyang.gov.cn` https 502／http 404。
- **可读性新增**：株洲、嘉兴、蚌埠、新乡本期均 200（延续上期结论）；南京 `fcj.nanjing.gov.cn` 须完整浏览器头；温州须 JPAAS（col1229206191）。

### 2026-12-02 期新增／修正（第 96 期实测）

> **本期住建部全站重新静态化：`MakeTime` 由 11-30 19:30:26 推进至 `2026-12-01 19:00:14`**，触发件即《城市建筑垃圾管理办法（征求意见稿）》（正文「发布时间」19:00:02）。政策发布、工作动态、标准公告、规章库、规范性文件库、政策解读六栏最新仍止 11-26／11-30，窗口内新增集中于文件库 6 件（1 规章草案＋5 国标稿＋1 估价师名单公告）。

- **★ 住建部 JPAAS `tagId` 分栏规则修正（重要）**：`tagId=「栏目-list」` **仅对政策发布／工作动态／标准公告／政策解读四栏有效**；**文件库（`vhiC3JxmPC8o7Lqg4Jw0E`）、标准征求（`Pgf4Z2WE0oiRbuRzvrIVA`）、规章库（`DDOs7kRcD3aqX6vDea1GY`）、行政规范性文件库（`CddoJMk2fUTffhM06m29m`）须用 `tagId=「内容1」`**，用「栏目-list」返回「模版内容不能为空！」（约 193 字节空壳）。本期 A 组与 G 组各自独立复现。另：Python `requests` 须 `r.content.decode('utf-8')`，直接 `r.text` 会按 ISO-8859-1 解码致正则全空。
- **天津**：通知公告真实入口为 `/xxgk_70/tzgg/`（`/zwgk_70/tzgg/` 404），`var item_<id> = {title, fileNum, url, doctime};` 内联数组 1 739 条可直接正则解析；决策意见征集 `/hdjl_70/jcyjzj/` 列表 `data-stime` 内联时间。
- **江西**：实域 **`zjt.jiangxi.gov.cn`（http）**，任务书所给 `jzt.*` DNS 不解析、`https` 502；`/{栏目}/{栏目}-articleList.json` 七栏（wjtz/gsgg/flfgg/gfxwj/dczj/zcfg100/zcjd）均可直读。
- **安徽**：`/wjgk/tzgg/index.html` 已变为 JS 壳页（仅 4 条导航），须走 `/site/label/8888` 全参数接口（`catIds`、`file=/jh4/zjt/xxgk/publicInfoList_newest2022`＋UA／Referer）。
- **上海**：`/zdgk/index.html` 必须并读 `index_2.html`；`<meta PubDate>` **仅到日无分钟**；详情页 `<title>` 仅栏名「建设管理」，标题一致性须读正文标题与「文件编号」字段。12-01 单日 3 件（556号 收录、539号 名单、584号 燃气指南）。
- **南京**：`/njszfbzhfcj/` 栏目目录为 shell，须从首页「政府文件及解读」抓 `202612/t20261201_*.html` 直链；详情含「生成日期」结构化字段。
- **嘉兴**：`jsj.jiaxing.gov.cn/col/col1229352091/art/2026/art_*.html` 可读，页面「发布日期：YYYY-MM-DD HH:MM」精确到分钟，正文含价格表。
- **河南省厅**：详情 http 301 → 须 `-L` 到 https；`<meta PubDate>` 带毫秒；落款常早 1 日（本期落款 11-30、挂网 12-01）。
- **云南**：公示公告栏 `/ywdt/gsgg/` 可读（「时间：YYYY-MM-DD HH:MM」＋「来源：处室」），但**部分正文为扫描图片无文字层**，条款不可核读时不得入正文。
- **烟台（新增两条踩坑）**：①局站 JPAAS **单页硬上限 12 条**（`pageSize=60` 实际只返 12 条），须翻页累积去重；②局站政策法规／城市更新栏详情正文普遍为**扫描件 PDF**（`var pdfUrl`），`pdftotext` 输出 0 字节，须 `pdftoppm -r 200` ＋ `tesseract -l chi_sim`；门户接口单页可返 30 条。
- **门禁脚本 `verify_brief.py` 两处修正（本期新检出）**：①细键命中前增加**标题相似度复核（阈值 0.34）**——历史存在「标题括注中引用他人文号」导致细键假命中（如「废止…9号文件的通知」被判为与「9号 征意结果反馈」同一文件），相似度不足时降级为警告并改走标题指纹；②追踪库重复建档检测的 `first_region` 取键，若首个分句无文号则退化为全文首个文号，避免「文号写在括注里」导致漏建档、进而误判重复建档。合并 1 组既有重复建档（建房规〔2026〕3号，主题 #402 并入 #223）。
- **不可达复测**：河北 412（第 8 期）、甘肃 DNS 000、青海 DNS 000（较「412 反爬」退化）、成都 412、泰州 `jsj.taizhou.gov.cn` 502、日照 502、合肥 521、襄阳 https 502／http 404；厦门／常州／泉州／洛阳／绵阳／大连／沈阳／唐山／芜湖／西安／宜昌／淄博／淮安／盐城／连云港／徐州／汕头／漳州／德州／湘潭／绍兴／金华／长沙／郑州 DNS 000。

### 2026-12-03 期新增／修正（第 97 期实测）

> **本期住建部全站重新静态化：`MakeTime` 由 12-01 19:00:14 推进至 `2026-12-02 18:00:35`**（触发件为 12-02 15:56 挂网的 建办〔2026〕71号「人工智能+城市治理」）。`<meta PubDate>` 批量改写陷阱仍在，窗口判定一律用正文「发布时间」。

- **住建部 JPAAS 新增请求头要求（A 组实测）**：`build/unit` 接口除 `tagId` 分栏规则外，**须附 `X-Requested-With: XMLHttpRequest` 与对应栏目 `Referer`**；缺该头时 `tagId=栏目-list` 返回 9 字节「模版内容不能为空」空壳、`tagId=内容1` 返回空 data。加上后八栏全部正常。
- **山西** `zjt.shanxi.gov.cn`：通知通报 `/zwgk/gztz/<yyyymm>/t<id>.shtml` 可直读，页面「发表日期」与落款一致（本期 863号 12-01）；**详情 `<title>` 仅「山西省住房和城乡建设厅」，标题一致性须读正文标题**；URL 节点日（t20261202）为栏目归档日、非发布日。
- **青岛** `sjw.qingdao.gov.cn`：本期 **http 200、https 超时**（与 11-28 期 https 200 相反，属间歇）；详情页标题下日期字段与落款同值，可判发布日。
- **烟台**：局站政策法规／城市更新栏详情正文普遍为扫描 PDF（`var pdfUrl` 指向 `/cms_files/filemanager/...pdf`），`pdftotext` 输出为空，须 `pdftoppm -r 200` ＋ `tesseract -l chi_sim` 逐页 OCR；本期 烟建住房〔2026〕30号 6 页即此法核读全文。
- **不可达复测**：河北 412（第 9 期延续）、甘肃 `zfcxjst.gansu.gov.cn` DNS 000／`zjt.gansu.gov.cn` 412、青海 DNS 000／412、成都 412、泰州 `jsj.taizhou.gov.cn` 502、日照 502、合肥 521、襄阳 https 502／http 404；**武汉门户专题 `3g.wuhan.gov.cn/ztzl/24zt/szfhcsgx` 为 ajax 动态加载**，静态取不到列表，须以主站栏目＋`zcfg.json` 交叉验证。
- **域名陷阱再确认**：济南／青岛／潍坊任务书所给 `zjj.*` 均不解析，真实入口分别为 `jncc.jinan.gov.cn`、`sjw.qingdao.gov.cn`；威海 `zjj.weihai.gov.cn` 首页仅工作动态、未见政策文件栏目入口。

### 2026-12-04 期新增／修正（第 98 期实测）

> **本期住建部全站重新静态化：`MakeTime` 由 12-02 18:00:35 推进至 `2026-12-03 16:47:58`**，部本级新增 3 件（收取 2 条：建办标函〔2026〕292号 好房子经验清单第三批、建法〔2026〕73号 法治宣教方案；18 项标准英文版公告按口径剔除）。`<meta PubDate>` 批量改写陷阱仍在，窗口判定一律用正文「发布时间：YYYY-MM-DD HH:MM」。

- **★ 烟台两站 JPAAS 分页突破（本期最关键，解决长期「只能读首 12 条」问题）**：局站 `zjj.yantai.gov.cn`（webId=179、tplSetId=GC2egDexn2qAbtVty6wAZ、tagId=「当前栏目list」小写 l）与门户 `www.yantai.gov.cn`（webId=1、tplSetId=uo2n7cvvGR8iPKdzxdBuu、tagId=「当前栏目列表」，另须 `unitType=ajax-xxgk`）**分页必须传 `paramJson={"pageNo":N,"pageSize":15}`**，否则无论 `pageSize` 传多大都只返首屏。加上后实现了 col22907 65 条／col22894 63 条／col22904 450 条／col22908 47 条／门户 col99956 900 条／col99961 299 条／col43171 421 条的**全量翻页核读**，这是本期能确证「Q4 目录零条目」「保租房 28号 零接续」的唯一手段。
- **烟台门户规范目录 col43171 口径**：条目 421 条，标题含「四季度／第四季度」共 67 条，但**无一条属 2026 年四季度**（最新仍为 2026 Q3、09-30 10:54 发布）。判「Q4 未发布」须做全量逐条年份匹配，不能只看首页。
- **北京 京建发〔2026〕555号 链接已失效**：第 85 期所用 `.../gfxwj40/xxyx/744164969/index.shtml` 本期实测 **404**；现行有效路径为 `.../qtzcwj/xxyx13/2026112314374495684/index.shtml`（PubDate 2026-11-20）。**引用旧期链接前须复测**。
- **北京规范性文件栏（补充）**：`/bjjs/xxgk/zcwj2024/qtzcwj/xxyx13/` 为当前有效目录，URL 中 `2026120217360999316` 前 8 位为挂网日、后 9 位为序列号，**不能作为成文日依据**（京建发〔2026〕418号 挂网 12-02、成文 11-30）。
- **武汉 `zcfg.json` 已 404**：原 `/xxgk/zcfgyjd_1/qtzdgkwj/zcfg.json` 本期返回 404，改读 `/xxgk/zcfgyjd_1/gfxwjsjk/` HTML 库（110 条、最新 DOCRELTIME 2026-10-12 武住更发〔2026〕21号，全表无 `/202611/`、`/202612/` URL）。**「JSON 条数≠最新成文日」的判零口径自本期起失效**，改以 HTML 库＋7 栏目交叉验证。
- **佛山** `fszj.foshan.gov.cn/zwgk/txgg/content/post_<id>.html` 可直读（http），列表页内联标题与日期；**详情页 `<title>` 仅站点名「佛山市住房和城乡建设局」**，标题一致性须读正文 `<h1>` 或首段。
- **杭州** `cxjw.hangzhou.gov.cn/col/col1229486199/`（规范性文件，pageId=1229486199、日期被 `<i>` 拆三段）；消防类文件另挂 `/col/col1229486232/` 类目，须并读。
- **温州** `zjj.wenzhou.gov.cn/col/col1229206191/`（政策文件），JPAAS 标准接口可读，详情页「发布日期」精确到分钟；征求意见类挂「决策意见征集」栏而非文件栏，须两栏并读。
- **广西** `zjt.gxzf.gov.cn` **须 http**（https 502），`/zfxxgk/fdzdgknr/wjtz/` 文件通知栏可直读。
- **青岛** `sjw.qingdao.gov.cn` 本期 **http 200、https 超时**（连续第 2 期与 11-28 期相反），确认「http/https 间歇」，采集须双协议各试一次。
- **天津决策意见征集** `/hdjl_70/jcyjzj/` 可直读，URL 中 `202611/t20261130_*` 为落款月／挂网日，公示期在正文。
- **不可达复测**：河北 412（第 10 期延续，栏目与详情全站 412）、甘肃 DNS 000／`zjt.gansu.gov.cn` 412、青海 DNS 000／412、安徽 `/site/label/8888` 仍「系统繁忙」、河南 `/xxgk/wjtz/` 止 2020、海南 `/szjt/0400/iframelist_gg.shtml` iframe 空壳、潍坊 `zjj.weifang.gov.cn` 000、台州 `jsj.taizhou.gov.cn` 502；**无锡 `zjj.wuxi.gov.cn`＝民族宗教事务局、扬州 `zjj.yangzhou.gov.cn`＝民族宗教事务局，勿误采**（本期实测 SiteName 后未采）。

### 2026-12-05 期新增／修正（第 99 期实测）

> **本期住建部再次全站静态化：`MakeTime` 12-03 16:47:58 → `2026-12-04 19:06:21`**，但触发件为「地方信息（dfxx）」栏 9 条地方新闻稿，**部本级窗口内无政策件**；八栏 JPAAS 全部 `success:true`，最新挂网日均止 12-03。`<meta PubDate>` 改写陷阱仍在（建法〔2026〕73号 PubDate 显示 12-03 16:48，正文「发布时间」实为 15:59:13）。

- **海南通知公告 iframe 已破解**：外层 `/szjt/0400/iframelist_gg.shtml` 仅含 `<iframe src="/szjt/0400/tablist.shtml">`，**内页 `tablist.shtml` 可直读标题＋时间＋栏目**（7 KB 静态），后续不必再记「iframe 不可读」。
- **天津政策文件**：`/xxgk_70/zcwj/` 与 `/xxgk_70/zcfg/` 均为 453 B「跳转中」页且 `getUrl=""` 为空；**政策性文件实读 `/xxgk_70/zcwj/wfwj/`（https，387 条内联数组）**，`gfxwj/` 404。同站两栏协议不一致（`tzgg/` http 200、`wfwj/` 须 https）。
- **西藏**：`/xxgk/zcfg/` 为 313 B JS 壳页，政策文件仅能从首页零散 PDF 链接取，无法按栏目枚举（新增半盲区）。
- **云南**：`/zfxxgk/zcwj/` 351 B 壳页、`/zfxxgk/` 347 B 壳页，政策文件只能靠 `/ywdt/gsgg/` 公示公告栏兜底（新增半盲区）。
- **域名／状态更正（本期实测）**：**聊城 `zjj.liaocheng.gov.cn` SiteName＝「聊城市住房和城乡建设局」**（旧记「非住建局」相反，已更正）；**长沙 `szjw.changsha.gov.cn`、日照 `zjj.rizhao.gov.cn`、泰州 `jsj.taizhou.gov.cn` 本期均 200**（旧记 502 作废）；台州真域仍未获（`zjj.zjtz.gov.cn` 000）；常州 `zjj.*` 跳转「房地产热力图平台」，非官网；保定 200 但仅 703 B IIS 默认页。
- **东莞**：`gkmlpt/api/all/796?page=1&sid=1` 的计数字段本期为 `total`（1822）而非 `post_count`，窗口判定仍以 `date`／`updated` 为准；详情 http 301 须 `-L`，标题在 `<h1>`。
- **山东**：https 仍 502、http 200；`search.jsp` 本期 GET／POST 均只回空壳或「共 0 条」，改渲染栏目页 `?number=SD1002` 取全量（通知公告共 **1994 条**）。
- **江苏**：政策文件栏 `infotypeId=2382` 恒返「共 0 条」，以全站检索（**1871 条**）兜底；详情页无完整 UA＋Referer 返 403。
- **烟台（★两处口径修正）**：①**`pdftoppm -r 200` ＋ `tesseract` 会把「5」误识为「3」**——第 98 期据此把 烟建住房〔2026〕30号 定金判为「3%」，本期签章 PDF 第 3 页裁图目视、门户文本、简明问答三源一致为 **5%**。**关键数字必须裁图目视，OCR 仅作定位**（`-r 300` 亦不稳定）。②**「全量检索」的条数会被分页上限截断**：上期记 col99956＝900、col22904＝450（均为整数页上限），本期翻至末页实得 **1081／814** 条，**判零完成的标志应为「末页不足 15 条」**，不能以「已取到整数页」自证全量。
- **烟台（CMS 有效性）**：`yxx`（有效期原文）、`sxrq`（失效时间戳）、`fzrq`（废止日期）三字段决定前端「有效／失效」标签，**必须读原始 `title` 与文本值**，不能只看标签文字；市司法局《2026 年 12 月 31 日前拟失效涉企行政规范性文件目录》（2026-07-01）可作年内到期项的第三方官方佐证（本期列保租房 28号、预制 24号、公租运营 30号，**未收绿建 2号**）。
- **武汉**：`zcfg.json` 本期 **恢复 200**（110 条、86,608 B、最新 DOCRELTIME 2026-10-12），上期 404 为间歇；判零仍只用「条数＋最新日期」，MD5 不可用。


### 2026-12-06 期新增／修正（第 100 期实测）

> **本期住建部未再静态化：`MakeTime` 仍为 `2026-12-04 19:06:21`（连续两日未变）**，八栏最新挂网日均止 12-03，部本级窗口内实质 **0 条**。本期窗口为「周六全天—周日晨」，是全年供给最低点：31 个省级部门中可达的 13 个最新挂网全部 ≤12-04，重点城市 8 市与武汉 8 通道全部零新增。

- **★ 住建部文件库 `pageNo` 翻页失效**：`/gongkai/...` 文件库传 `pageNo=2` 仍返回第 1 页同一批内容，**不能在文件库上做「末页判定」**；本期改以「首页内联 47 条政策 + 文件库首屏 30 条」交叉核验（首屏最新已追溯至 11-20 前后，不影响窗口判定）。
  - **兜底口径**：部本级判零优先用**八栏 JPAAS**（`tagId` 分栏 + `X-Requested-With`），JPAAS 的 `pageNo` 正常；仅当 JPAAS 全栏不可用时才退回文件库首屏。
- **山西** `/zwgk/gztz/` 列表 `href` 用**单引号**包裹（`href='...'`），正则须写 `href=["\']`，否则本期初期误判「本栏 0 条」。
- **贵州** `/zwgk/zxwj/` **整栏 502**（列表与详情全不可读），贵州省住建厅文件栏本期为盲区，只能靠省政府门户转载交叉验证（转载件按域名口径不得收录，仅作线索）。
- **西藏** `/xwzx/tzgg/` **可直读**（与 `/xxgk/zcfg/` 的 JS 壳页相反）——西藏政策件应优先从此栏取，而非政策文件栏。
- **天津** `/xxgk_70/zcwj/wfwj/` 本次实测内联数组 **1744 条**（上期记 387 条为分页后首屏），可一次性取全量；判零仍以「全部条目日期 ≤ 窗口起点」为准。
- **日照** `zjj.rizhao.gov.cn` 本期 **200**（上期记 502），确认间歇性，采集须重试。
- **株洲** `zjj.zhuzhou.gov.cn` **间歇可用**（同一分钟内 200／超时交替），建议 2 次重试 + 15s 超时。
- **浙江** JPAAS 除 `X-Requested-With` 外，`paramJson` **须整体 URL 编码**（未编码时返回 `success:false`、data 空）；`pageId` 不能按规律推，须从栏目页 `queryData` 正则提取。
- **★ 烟台局站 `MakeTime` 不能作为判零依据**：本期局站 `MakeTime` 仍是 `2026-12-04 16:47:41`（两日未变），但 12-04 **确有栏目挂网**（公示许可栏最新 12-04）——说明 **CMS 静态化与栏目入库不同步**。判零一律以「四栏／六栏全量翻至末页、末页不足 15 条」为准；门户 `MakeTime` 本期推进至 `2026-12-05 19:23:42`，触发件为非住建内容。
- **★ 武汉「互动交流—调查征集」详情页为纯前端渲染**：`/hdjl_44/dczj_1/detail.shtml`（含 `?collectionId=2263`、`&siteId=44&status=0` 全参数）实测 **HTTP 200 但正文只是表单壳**（「当前位置：首页 > 互动交流 > 调查征集｜征集结果／意见提交」+ 验证码），**程序化取不到征集正文**；`list.shtml`／`index_1.shtml`／`dczj_list.shtml` 均 404。已试 7 种路径全部失败。
  - **处置**：该类页面**不得作为条目原文链接**引用（违反「链接须与标题内容一致」铁律）。若必须列示，只能由列表项标题＋挂网时间佐证，并将条目**降为低置信度线索**、在正文显式标注「原文静态不可读、细则待核实」。正式核实入口应为「武汉局政策法规栏印发件」或「湖北省住建厅转发件」。
- **范围外兜底（21 市扫描）本期仅 1 条落窗**：东莞 12-05 14:33 房屋产权无争议公示（单一公示，剔除）。**南宁 南住建〔2026〕474号 挂网 12-04 17:03 落在第 99 期窗口内**，但历史 99 期 `ititle` 检索零命中 → 属第 99 期漏采，本期以补获收录（标【首次出现】，不属「多次出现」）。**教训：100% 依赖「窗口」会漏掉「窗口内但当日未覆盖到」的件，补获机制必须保留**（判重键为文号＋标题，与期次无关）。
- **不可达复测**：河北全站 412（第 13 期延续）、甘肃／青海 DNS 000、安徽 `/site/label/8888` 系统繁忙、潍坊 000、台州 000。

### 2026-12-07 期新增／修正（第 101 期实测）

> **本期住建部仍未静态化：`MakeTime` 保持 `2026-12-04 19:06:21`（连续第 4 日）**，八栏最新挂网日均止 12-03。窗口为**周日全天**，八组同向零新增（省级可达 13 家 ≤12-04、重点城市 8 市 ≤12-04、武汉 9 通道 ≤11-27、范围外 30 市 ≤12-04、烟台 9 栏末页最新 12-03）。唯一收录为**补获**：东莞好房子经验清单（挂网 12-04 11:48，第 99 期范围外组漏采）。

- **住建部栏目入口更正**：`/gongkai/zc/wjfb/`、`/gongkai/zc/bzgg/` 均 **404**；现行入口为 **`/zhengcefabu/`** 与 **`/gongkai/fdzdgknr/bzgg/`**。部本级不设独立「通知公告」栏（`/gongkai/zc/tzgg/`、`/gongkai/fdzdgknr/tzgg/`、`/gongkai/zc/gggs/` 全 404），通知类并入文件库与政策发布。
- **住建部文件库 `pageNo` 翻页本期正常**（第 100 期「翻页失效」属间歇）：`pageNo=2` 返回 11-20—11-24 区间，与首屏无重叠。判零仍建议「JPAAS 八栏为主、文件库首屏为辅」。
- **★ 实域更正（连续多期记错，本期实测）**：**海南＝`zjt.hainan.gov.cn`、内蒙古＝`zjt.nmg.gov.cn`、西藏＝`zjt.xizang.gov.cn`**（三者 `zfcxjst.*` 均 DNS 000）；**青海＝`zjt.qinghai.gov.cn`**（任务书 `jst.*` DNS 000，且 412）。
- **范围外城市真实域名新获（G 组 30 市扫描，此前记为不可达／未知）**：潍坊 `jsj.weifang.gov.cn`、台州 `jsj.zjtz.gov.cn`（旧记「真域未获」作废）、洛阳 `lyszjj.ly.gov.cn`、南阳 `zjw.nanyang.gov.cn`、连云港 `jsj.lyg.gov.cn`、沈阳 `jw.shenyang.gov.cn`、岳阳 `jsj.yueyang.gov.cn`、漳州 `jsj.zhangzhou.gov.cn`、宜宾 `jsj.yibin.gov.cn`。无锡 `zjj.wuxi.gov.cn`／扬州 `zjj.yangzhou.gov.cn` 仍为民族宗教事务局（第 3 次证实）。
- **贵州 `zfcxjst.guizhou.gov.cn/zwgk/zcwj/zxwj/` 已从 502 恢复 200**（第 100 期整栏 502），最新 11-25；公告公示 `/xwzx/gggs/` 仍为 layui 空壳。
- **东莞 `gkmlpt` 详情页 `<meta name="ArticleTitle">` 本期可读**（此前记「只有 `<h1>`」），与 `<title>` 一致，标题一致性可双锚点校验；正文附件 xls 直链形如 `/attachment/0/451/451670/<id>.xls`，可直接解析（第 101 期据此核读 6 个项目做法）。
- **武汉「互动交流—调查征集」**：列表走 **IGI 接口 `/IGI/opinion/web/list?siteId=44`**，返回 `htmlContent`（本期 72 条、56,744 B）**可读通知正文**，**但办法条文无附件、详情页仍是表单壳** → 仍不得作条目原文链接；另第 100 期所引 `t20260909_2845140` 实为「一元路拆除审批公示」，**标题不符，该链接作废**。
- **烟台 12 月口径（本期实测确认）**：绿建 2号 剩 2 天（12-09）为唯一「有效但 Q3 部门目录／市司法局拟失效目录／续期件三重皆无」的孤件；物业 13号（失效 525 天）与物业招投标 34号（失效 718 天）**CMS 标签已是「失效」**，不可再称「库标有效」；28号 是**废止决定**、接续为 29号（2027-03-01 施行）；Q4 目录未发（col43171 全量 424 条、0 条 2026 四季度）。

### 2026-12-08 期新增／修正（第 102 期实测）

> **本期住建部恢复静态化：`MakeTime` 由 12-04 19:06:21 推进至 `2026-12-07 18:27:43`**（连续 4 日停滞被打破），部本级 12-07 16:20—18:28 集中挂网 8 件（2 政策件＋6 项标准征意；1 件燃气隐患判定准则按公用口径剔除）。八栏 JPAAS 全部 `success:true`，文件库首屏已覆盖至 12-07，无索引滞后。

- **★ 天津新增漏采盲区（重要）**：`/xxgk_70/tzgg/` 通知公告内联数组（约 1744 条）**不包含规范性文件**；规范性文件（如 津住建发〔2026〕10号 公租房实施细则，发文 12-07）只在 **`/xxgk_70/zcwj/wfwj/zcxwj/`**（政策性文件→规范性文件）挂网，该栏**与 tzgg 数组完全独立**，最新条目即可早于 tzgg。**本期起天津须两栏并读**。另：该件 **URL 202612/t20261203 ≠ 文章成文日 12-01 ≠ 发文日 12-07**，三个日期互不相同，判窗口一律用页面「发文日期」。
- **★ A/G 双组复核必要性（判零铁律补充）**：「窗口内零新增」的结论**不得由单一采集组认定**。本期 A 组初次报告漏列 建办市函〔2026〕288号（政策发布栏首位、12-07 16:45:50），由 G 组独立复核查出并经主代理核读正文补入。**凡「部本级零新增」，须以「政策发布栏首条挂网日」独立复核，不能只看文件库／标准征求通道。**
- **浙江** `jst.zj.gov.cn`：标准批准公告在 `/col/col1229165377/`（公告公示→科技设计处），不属「政策文件」栏；同批 3 条于 12-07 09:36—09:51 集中挂网，落款成文日为 07-06／07-09／09-01（与挂网日相差 3—5 个月），**不得以落款日期判窗口**。`zjt.zj.gov.cn` 为错域（DNS 000）。
- **辽宁** `zjt.ln.gov.cn`：行业标准公告详情 `.../xybz/<ts>/index.shtml` **无 `<meta PubDate>`**，页面「发布时间：YYYY年MM月DD日」只到日；正文落款常早于挂网 5 日（本期 12-02 落款／12-07 挂网）。
- **黑龙江** `zfcxjst.hlj.gov.cn`：`/zfcxjst/c114764/202612/c00_<id>.shtml`（公示公告）可直读，`<meta PubDate>` 精确到秒、页面「日期」精确到分钟，二者差 1 分钟，取 meta。文号为「第 1943 号」式（无机关代字），按标题指纹判重。
- **广西** `zjt.gxzf.gov.cn`：**须 http**（https 502）；`/zfxxgk/fdzdgknr/wjtz/t<id>.shtml` 可直读，页面同时有「发文字号／发布日期」，`<meta PubDate>` 与页面时间一致。
- **海南** `zjt.hainan.gov.cn`：`/szjt/0401/202612/<hash>.shtml` 可直读，**征求意见稿附件正文可能在页面下方同页渲染但内容为空壳**（本期容积率奖励细则的奖励比例未在 HTML 披露），量化指标须另取附件。
- **新疆** `zjt.xinjiang.gov.cn`：`/xjzjt/c113382/202612/<hash>.shtml` 可直读，**无 `<meta PubDate>`**，取正文「发布时间：YYYY年MM月DD日」；列表标题由 JS 填充。
- **江西** `zjt.jiangxi.gov.cn`：**须 http**（https 502）；意见征集详情 `/jxszfhcxjst/dczj/pc/content/content_<id>.html`，`<meta ArticleTitle>`／`PubDate` 可读。
- **武汉（★两处口径）**：①`/zwdt/zgdt/`（焦点新闻）与 `/zwdt/jdxw/`（住更动态）**两栏内容互换**，须按内容归类、不按路径归名；②详情页 `<h1>` 恒为站名，**标题核对只能用 `<meta ArticleTitle>`＋`<meta PubDate>`**；③`3g.wuhan.gov.cn` 已 **NXDOMAIN**，门户专题改走 `www.wuhan.gov.cn/ztzl/24zt/szfhcsgx/`；④`zcfg.json` 本期恢复 200（110 条、最新 DOCRELTIME 2026-10-12），全库无 202611／202612 URL，可作判零硬证据。
- **烟台**：①**局站 `MakeTime` 已推进至 2026-12-07 15:18:47**（仍不能作判零依据，须九栏翻至末页）；②**Q1／Q3 目录详情页 `PubDate` 被 CMS 迁库改写为 2026-12-04 09:32／09:39**，`ArticleTitle` 仍为季度名，**年份以标题为准**；③**城市更新 烟更指发〔2021〕2号 第二十九条原文「有效期至 2022 年 9 月」、3号「有效期一年」**——空窗已达 4 年 3 个月（此前「2021 年后期失效」口径作废）；④绿建 烟建节科〔2023〕2号 12-09 届满，九栏全量标题匹配零接续件，属「有效但 Q3 目录／司法局拟失效目录／续期件三重皆漏」的孤件。
- **范围外**：常州真域 **`zfhcxjsj.changzhou.gov.cn`**、台州真域 **`jsj.zjtz.gov.cn`**（本期可达）；潍坊 `jsj.weifang.gov.cn`、洛阳 `lyszjj.ly.gov.cn`、南阳 `zjw.nanyang.gov.cn`、宜宾 `jsj.yibin.gov.cn`、岳阳 `jsj.yueyang.gov.cn`、漳州 `jsj.zhangzhou.gov.cn`、沈阳 `jw.shenyang.gov.cn` 延续可达。不可达：河北全站 412（第 14 期）、甘肃 DNS 000／`zjt.gansu.gov.cn` 412、青海 412、厦门／泉州／宜昌／襄阳／唐山／芜湖／大连／郑州 DNS 000、成都 412、石家庄栏目 412。
- **国产数值陷阱复现**：天津细则正文「2O24」（字母 O）式录入瑕疵仍在（见 烟建〔2023〕34号），判有效期须容错。

### 2026-12-09 期新增／修正（第 103 期实测）

> **本期住建部 `MakeTime` 继续推进**（12-07 18:27:43 → 本期窗口内再有新政发布栏挂网），八栏 JPAAS 全部 `success:true`，无索引滞后。窗口 12-08 08:00—12-09 08:00，八组并行，候选 16 条经全历史 647 条 `ititle` 精确判重后收录 **8 条**，剔除 6 条重复（江西行政处罚指引／辽宁 BIPV／广西三项标准／海南容积率奖励／宁夏墙体材料／天津公租房细则）。

- **★ 新疆标题填充口径更正（此前记「列表标题由 JS 填充」，作废）**：`/xjzjt/c113382/zwgk_list.shtml` 标题**已内联**于 `<span class="fr">日期</span><a>` 结构中，`curl` 即可直读，无需渲染；但**`/202612/` 目录裸路径一律 403**，只能经栏目页 `zwgk_list.shtml` 取条目。
- **★ 武汉规范性文件库口径更正**：`/xxgk/zcfgyjd_1/gfxwjsjk/` 为 **36 条（2 页）**、使用 `<table class="info-list"><tr><td><a>…<td class="wjtime">` 结构（**非 `<li>`**，按 li 解析得 0 条）；此前记载的「约 110 条」实指 `/qtzdgkwj/zcfg.json`（市府＋局发文合并库，**顶层为 `{"data":[…]}`**，须取 `.data`）。两者不可混称。
- **湖南** `zjt.hunan.gov.cn`：**https 仍 502**（连续多期），须全程 **http**；通知公告目录 **403**，改走省级搜索 API（`pageSize=20` 可翻页、返 `total=4671`），`publishedTime` **带 8 小时偏移**，判窗口必须回详情页读 `<meta PubDate>`。
- **安徽** `dohurd.ah.gov.cn`：`/wjgk/tzgg/index.html` **已恢复静态内联**（`li.even/odd` → `div.doc-title a[title]` ＋ `div.doc-time span.date`），不再依赖 `/site/label/8888`（该接口仍返 **31 B「系统繁忙」**）；政策文件栏本期未能接口核验。
- **江西** `zjt.jiangxi.gov.cn`：`/{栏目}/{栏目}-articleList.json` 七栏全 200，但条目 **`urls` 字段是 JSON 字符串**，须二次 `json.loads` 才能取链接；`id` 为雪花号，详情路径 `/{栏目}/pc/content/content_<id>.html`。
- **河南** `hnjs.henan.gov.cn`：**`/xxgk/zcfg/` 已 404**；政策类入口改为 `/zwdt/gsgg/`（通知公告）＋`/xxgk/zcjd/`（政策解读）。首页 href 池党建／市县动态占比高，直接全量抓取噪声大。
- **天津** `zfcxjs.tj.gov.cn`：`/xxgk_70/tzgg/` 内联数组本期 **1745 条**（http 301→https）；`/xxgk_70/zcwj/wfwj/zcxwj/`（规范性文件）为 **17 条静态列表**，与 tzgg 数组完全独立——第 102 期「两栏并读」铁律本期再次验证（津住建发〔2026〕10号 只在规范性文件栏）。
- **黑龙江** `zfcxjst.hlj.gov.cn`：本站可达，但**附件服务器对中文文件名 pdf/docx 一律 404**（本期两件均实测）；正文 HTML 可读，附件类量化条款不可核读，须在摘要中标注「附件未读」。
- **浙江** `jst.zj.gov.cn`：**详情页 `<title>`／`<meta ArticleTitle>` 用「省建设厅」而非「浙江省住房和城乡建设厅」**（本期《市政基础设施工程电子文件归集技术指南》即此例），子代理按习惯补全机关名会导致标题与原文不一致，**标题一律以 `ArticleTitle` 原文为准**。
- **四川** `jst.sc.gov.cn`：`/scjst/gfxwj/` 详情页**同时渲染「发文字号」字段**（本期 川建行规〔2026〕7号 可读），子代理报「无文号」属漏读；成文日／发布日期常差 1—6 天，判窗口用「发布日期」。
- **判重留痕（本期 6 条重复，均经全历史 `ititle` 全文检索确认）**：江西行政处罚指引（第 102 期第 4）、辽宁 BIPV 标准（第 102 期第 7）、广西三项标准（第 102 期第 9）、海南容积率奖励（第 102 期第 3）、宁夏新型墙体材料征意（第 99 期第 7）、天津公租房实施细则（第 102 期第 2）；株洲建筑业高质量发展征意实收于 **第 99 期第 3**、山西加装电梯技术标准实为 11-24 发布（**第 90 期第 11**），G 组「补获」建议不成立。

### 2026-12-10 期新增／修正（第 104 期实测）

> **本期住建部全站重新静态化：`MakeTime` 由 12-07 18:27:43 推进至 `2026-12-09 17:41:56`**，触发件为 12-09 14:29—14:59 同批挂网的 **10 项标准征求意见**（不是政策件）。政策发布栏首条仍为 12-07 16:45、规章库止 11-26（部令 62 号）、规范性文件库止 08-28（建房规〔2026〕3号）、标准公告止 12-03。`<meta PubDate>` 批量改写陷阱仍在，窗口判定一律用详情页正文「发布时间：YYYY-MM-DD HH:MM」。

- **★ 山东省厅列表唯一可用口径（解决长期「判零」误判）**：`POST http://zjt.shandong.gov.cn/module/xxgk/search.jsp`，参数 `texttype=0&currentnum=1&jdid=407&divid=div160091&infotypeId=&fbtime=YYYY-MM-DD`。**必须带 `fbtime` 才按日期倒序**（共 6684 条）；不带该参数时按相关度乱序，首屏混排 2020／2025 年条目，窗口内新件会被挤出视野——这是多期误判「山东零新增」的直接原因。另：`col102884` 栏目页正文实为「政务信息公开指南」条目，不是通知列表，真实条目只能经 search.jsp 取。
- **★ 住建部 A／G 双组复核再次生效**：A 组报告「3 条标准征意」，G 组独立复核为 **10 条**（漏 7 条）。判零／判数量的结论**不得由单一采集组认定**，凡「标准征求」栏，须以首页内联＋逐条详情核日期计数，不能只信首屏 3 条。
- **嘉兴** `jsj.jiaxing.gov.cn`：JPAAS webId=**3197**、tplSetId=**xKgzC9nQzOZTemhv2ln8J**、tagId=「信息列表」、pageId=1229352091，`paramJson` 需 URL 编码。
- **深圳**：政策法规栏现行路径为 **`/xxgk/zcfgs/zcfg/index.html`**（旧记 `/xxgk/zcfg/` 已 **404**），表格结构日期为两位年 `YY-MM-DD`。
- **烟台（本期台账实测，三处文号更正）**：①预制构件为 **烟建质安〔2023〕24号**（非「烟建〔2023〕24号」），`sxrq`=2026-12-12；②公租房运营为 **烟建住房〔2021〕30号**（非「2023〕30号」），`sxrq`=2026-12-20；③**「28 号废止、29 号接续」指 2026 年的 烟建住房〔2026〕28号／29号**（12-01 17:07／17:10 挂网，新办法 2027-03-01 施行至 2032-03-01），与 2023〕28号（保租房，`sxrq`=2026-11-13，零接续）**不是同一文件**。
- **烟台（绿灯项状态）**：绿建 **烟建节科〔2023〕2号** `yxx`「有效期至 2026 年 12 月 09 日」、`sxrq`=1796745600000，**12-09 已届满**，`fzrq` 为空（期满非废止）；局站 4 栏＋门户 4 栏合计 **2944 条**标题匹配「绿色建筑／标识」零续期件。**Q4 目录仍未发布**：门户 col43171 全量 **424 条**、最大日期 2026-10-27，2026 年四季度标题 0 条，最新仍为 Q3（09-30，部门 18 件／市级 28 件）。
- **烟台（上期结论修正）**：「Q3 未列目录但库标有效 2 件」中，**物业信用 13号 `sxrq`=2025-06-30 早已失效 528 天**，不成立「库标有效」；**不存在第 3 件**——唯一「有效未列」的 烟建住房〔2026〕6号（以旧换新补贴券细则，`sxrq`=2026-12-31）**统一登记号为「无」，本非规范性文件**。
- **武汉**：8 通道全 200，窗口内全站零挂网（住更动态 12-07、焦点新闻 12-07、通知公告 11-18、规范性文件库 09-24 共 36 条／2 页、政策解读 10-12、政策问答 06-29、城市更新专题 10-30、`zcfg.json` 110 条最新成文 10-12，全库无 202611／202612 URL）。
- **不可达复测**：河北全站 412（第 15 期延续）、甘肃 DNS 000、青海 412、浙江「公告公示」col1229165367 接口仅返机构介绍（半盲区延续）、漳州 `jsj.zhangzhou.gov.cn` 502、连云港 `jsj.lyg.gov.cn` 502、吉林 `xxgk.jl.gov.cn` 栏目 JS 渲染、云南 `/zfxxgk/zcwj/` 仍 351 B 壳页。

### 2026-12-12 期新增／修正（第 105 期实测）

> **本期住建部全站重新静态化：`MakeTime` 由 12-09 17:41:56 推进至 `2026-12-11 17:26:23`**，触发件为 12-11 16:32 挂网的 建办厅〔2026〕37号（电子执业印章平台标准）与 17:14 的一级造价工程师注册公示；**政策发布栏最新仍止 12-07**，规章库止 11-26、规范性文件库止 08-28、标准征求栏止 12-09（10 件，属第 104 期）。窗口为 47 小时（12-10 08:00—12-12 07:00，含 12-11 未出刊），八组并行，候选 19 条，收录 11 条（首次 10／延续 1）。

- **★ 门禁 `verify_brief.py` 修正（本期新检出，重要）**：粗键只取「年-序号」，本意是防「代字写法差异」（建办厅 vs 建办厅函、川建行规 vs 川建）导致漏判，但**完全不同机关的同序号也会落进同一粗键**；当两标题都套「关于印发《…管理办法》的通知」模板时，字符相似度会越过 0.55 阈值，从而误判「重复收录」并阻断发布。本期实例：川建行规〔2026〕11号 与 烟建城乡〔2026〕11号（相似度 0.55）、津住建发〔2026〕11号 与 烟建城乡〔2026〕11号（0.65）。**已加 `org_compat()`：粗键命中须叠加机关代字兼容性（首字相同或一方为另一方子串），否则降级为「文号疑似碰撞」提示。** 改后本期由 2 项阻断转为 3 条 `[!]` 提示、结论通过。
- **★ 贵州维修资金细则＝延续跟进（判例）**：2026-08-25 该省已发《住宅专项维修资金管理实施细则（征求意见稿）》（第 1 期前后建档，tracking 主题「住宅专项维修资金管理省级细则」），12-10 挂网的 PDF 为**定稿**（正文标题作「住宅维修专项资金管理实施细则」，**词序与征意稿不同，易被误判为两个文件**）。判据：同省、同主题、同制度类型、间隔 3.5 个月，PDF 无「征求意见稿」字样且条文完整（含第一条制定依据、第四至六条职责分工）。→ **凡「征意稿→定稿」标题词序微调者，须开 PDF 正文核有无「征求意见稿」字样再定档。**
- **贵州** `zfcxjst.guizhou.gov.cn`：政策件详情**首测 502、第 2 次即 200**（82612 B），属间歇；附件 PDF 走相对路径 `./P0<id>.pdf`，`pdftotext -layout` 文字层完整。政策件仍挂公告公示栏 `/xwzx/gggs/qt/`，政策文件栏当日仅 8 条暂扣安许处罚决定书。
- **天津** `/xxgk_70/zcwj/wfwj/zcxwj/`（规范性文件）**独立于 tzgg 内联数组**再次证实：津住建发〔2026〕11号 只在规范性文件栏，tzgg（1746 条）不含；该件 URL 月 202612／成文 12-08／发文 12-11 三者互不相同，判窗口用页面「发文日期」。
- **上海** `/zdgk/index.html` **可翻至第 3 页**（首页 12-01、`index_2` 11-13、`index_3` 10-28）→ 旧记「仅 2 页 20 条」**作废**；`/gfxwj/` 列表「2027-01-01」为施行日、首条 `PubDate` 实为 09-29（旧文重挂陷阱再现）。
- **山东** `search.jsp` 带 `fbtime=2026-12-10`（`texttype=0&currentnum=1&jdid=407&divid=div160091&infotypeId=`）返回 **6684→1998 条按日期倒序**，首条 12-10 为房地产开发企业资质核准（剔除）；**政策性条目最新为 12-09**，12-11 仅政策解读（建筑垃圾计价，原文件 12-08 已收第 103 期）。
- **青岛** `sjw.qingdao.gov.cn` 本期 **https 超时、http 200**；详情页 `<title>` 直接含完整标题（与「详情无 ArticleTitle／PubDate」的旧记不冲突），`<meta name="DocRelTime">` 精确到分。
- **佛山** 列表 `/zwgk/txgg/` 内联时间＝详情「发布时间」（post_7371531 均 18:37）；`<meta ArticleTitle>` 含 `<br/>` 须清理；`<title>` 仅站名。
- **河北** 首页 **200 可读**（42 KB），栏目与详情**仍全站 412**（第 16 期延续）；Playwright 渲染后仅 319 B 空壳 → 首页可见 12-10／12-11 三条标题但条款不可读，一律不收。
- **湖南** 12-11 10:03—11:10 规范性文件栏**一次性补挂 5 件**（湘建维 144／134／143／133、湘建房 103），成文 2026-09-10—12-04，其中 144／134／143 已在通知公告栏先行公开（12-08／11-25）→ 判「库集中补录」，不计新增。
- **不可达复测**：甘肃 `zjt.gansu.gov.cn` 412／`zfcxjst.*` DNS 000；青海 412（带 UA 仍 412）；浙江公告公示 col1229165367 接口 **502**（openresty）；杭州消防栏 col1229486232 **404**；宁波通知公告 col1229322076 空栏（「模版内容不能为空」）；连云港 `jsj.lyg.gov.cn` 502、漳州 `jsj.zhangzhou.gov.cn` 502、襄阳 502/404、合肥 521、日照 502；绍兴／泉州／唐山／大连／芜湖 DNS 000。

### 2026-12-13 期新增／修正（第 106 期实测）

> **本期窗口 24 小时（12-12 07:00—12-13 07:10，周日），全国住建系统近乎零供给**：住建部 `MakeTime` 虽由 12-11 17:26:23 推进至 `2026-12-13 00:00:47`，但属**凌晨 0 点定时重建**（无对应新件）；八栏 JPAAS 全部 `success:true`，政策发布栏首条仍为 12-07 16:45 的 建办市函〔2026〕288号。22 家省级站最新挂网件全部 ≤12-11 且均为公示／名单类；重点 8 市 7 市零新增；武汉 11 通道全零；范围外 25 市仅南通、苏州有实质内容。**收录 3 条，全部为第 105 期窗口内漏采的回溯补获**（南通 通住建房〔2026〕158号 详情 12-10 17:19、辽宁消防专项工具箱 12-07、苏州 苏州建函科〔2026〕208号 12-11 15:27）。

- **★ 烟台 绿建 烟建节科〔2023〕2号 到期日更正（重要，推翻第 90 期结论）**：门户与局站两版 PDF 第三十三条**裁图目视**一致为「本办法自 **2023 年 12 月 15 日**起施行，**有效期至 2026 年 12 月 14 日**」。CMS `sxrq`=2026-12-09（1796745600000）录早 5 天，第 90 期据此判定「12-09 届满」**应作废**；Q3 目录／市司法局拟失效目录／九栏续期检索三重皆无。→ **判有效期以原文条款＋裁图为准，`sxrq` 只能作参照**（本期 28号、2号 两件时间戳与文本相差 1—5 天）。
- **烟台 预制 烟建质安〔2023〕24号 12-12 届满**（第四十八条裁图确认），今日为无有效期第 1 天；年内 4 件到期项中 2 件零接续（保租房 28号、预制 24号）。
- **烟台 公租房 9号→29号 过渡口径**：9号 已由 烟建住房〔2026〕28号 决议废止，CMS 仍显「有效至 2031-07-01」；29号 自 **2027-03-01 施行至 2032-03-01**，准入已由「常住户口 3 年」改为「**户口 1 年以上；或居住证＋连续社保 12 个月**」。中心区运营 30号（12-20 到期）与 29号 **无重叠**，需单独立项。
- **烟台门户列表结构与局站不同（解析坑）**：col99956／99959／99961 条目为 `<li class="bt-main-r-ul-li">`，**日期在第二个无 class 的 `<span>` 内、文号在 `<span class="date">` 内**；套用局站 `<a>…</a><span>` 规则会导致日期列**全为空**（易误判「日期缺失」）。col45031（意见征集）为 `<li class="yjzj-list">`，日期写在「开始日期：… 结束日期：…」文本里。col43171（规范目录）仍是局站式结构。
- **南通** `zj.nantong.gov.cn`：`/ntsfgj/bmwj/content/<uuid>.html` 可直读，`<meta ArticleTitle>`／`<meta PubDate>` 精确到分钟；**列表日期可能晚于详情 PubDate**（本期列表 12-12 09:00、详情 12-10 17:19:32），判窗口一律用详情。
- **辽宁** `zjt.ln.gov.cn`：`/zjt/tfwj/cswj/<ts>/index.shtml` 详情 `<title>` 即完整标题，`<meta PubDate>` 只到日；正文仅一段印发语，**制度条款全在附件 xls**（本期 13 条工具箱），须下载解析。
- **苏州** `zfcjj.suzhou.gov.cn`：本期详情页 `<meta ArticleTitle>`／`<meta PubDate>` **重复出现三次**，其中一组为错误值（`2026-12-11 03:26`），取**最后一组**（15:27:12）；正文 PDF 为扫描件，须 `pdftoppm` 目视。
- **南京** `fcj.nanjing.gov.cn`：首页内联 `./njszfbzhfcj/202612/t20261211_*.html`；详情 `ArticleTitle`／`PubDate` 可读，页面顶部有「生成日期／生效日期／废止日期」结构化字段；**标题与正文标题可能不一致**（本期标题「业主委员会、管理委员会指导细则」vs 正文「业主委员会、物业管理委员会指导细则」）。
- **不可达复测**：河北全站 412（第 17 期延续）、甘肃 412／DNS 000、青海 412、湖南 tzgg 目录 403（搜索 API 兜底）、吉林 `/zwgk/zcwj/` 404、黑龙江政策解读 c114792 栏目码失效、云南／西藏政策文件栏壳页、新疆 `/202612/` 裸路径 403；株洲间歇、岳阳 GBK＋JS 拼接不可解析、襄阳 404、连云港栏目 404。
- **山东 search.jsp 口径再变**：本期 `infotypeId` **留空返「共0条」**，须分别用 `SD1002`（通知公告 1 998 条）与 `SD1003`（工作动态 1 386 条）查询；G 组另路 POST 带 `fbtime=2026-12-12` 可返 6 684 条按日期倒序。**两条通道并存，采集须双试**。
- **浙江**：政策文件 col1229159074 的 tagId 本期实为「法定主动公开内容子栏目」入口，「当前栏目列表1a」取回 24 条（止 11-06）；col1229165377 用「当前栏目列表1a」＋pageSize=50 正常。
- **广西**：12-11 18:03／18:05 两件标准征意系第 105 期第 9、10 条的**再挂**（同一文件两次挂网），判重须按文号而非 URL。

### 2026-12-15 期新增／修正（第 108 期实测）

> **本期窗口 24 小时（12-14 07:10—12-15 07:05，周一全天至周二晨），供给恢复**：住建部 `MakeTime` 由 12-11 17:26:23 推进至 `2026-12-14 18:53:06`，但触发件为《注册监理工程师名单公告》（公告 2026 年第 175 号，12-14 18:53:11）属**剔除项**；八栏 JPAAS 全部 `success:true`，政策发布栏首条仍为 12-07 16:45 的 建办市函〔2026〕288号，本级**连续第 5 期零政策件**。省级与重点城市集中出件 13 条（首次 11／多次 0／延续 2），全部为 12-14 当日挂网、无回溯补获；烟台 **0 条**。

- **★ 住建部栏目路径更正（重要，任务书路径 404）**：正确路径为 `/gongkai/zhengce/gzk/`（政策库）、`/gongkai/fdzdgknr/zqyj/`（征求）、`/gongkai/fdzdgknr/zcjd/`（解读）；标准征求列表显示 12-15 为反馈截止日（该件 12-07 已收第 102 期）。`MakeTime` 推进 ≠ 有新政策件，须逐栏核首条日期。
- **★ 天津新增入口（决策意见征集栏）**：`https://zfcxjs.tj.gov.cn/hdjl_70/jcyjzj/202612/t20261214_7686972.html` — `/hdjl_70/jcyjzj/` 为「决策意见征集」独立栏目，**与 `/xxgk_70/tzgg/`、`/xxgk_70/zcwj/wfwj/zcxwj/` 均不互通**，三栏并读。本期《存量房屋交易资金监管办法（征求意见稿）》仅此栏可见。
- **★ 北京实域**：`zjw.beijing.gov.cn`（市住建委）——征意详情为动态页 `/hudong/zhengji/zfhcxjsw/detail.html?id=...`，无 `ArticleTitle`，标题取自页面正文／官方接口，子代理已用接口核。
- **★ 青岛** `sjw.qingdao.gov.cn` 本期 **http 200、https 失败**；详情 `<title>` 与正文一致（无 `ArticleTitle`），`<meta name="DocRelTime">` 12-14 16:33 精确到分。**上期疑漏提示**：12-11《房屋征收评估办法》疑为第 107 期漏采，本期未计入（补收须另判）。
- **★ 深圳**：政策法规栏现行路径 `/xxgk/zcfgs/zcfg/`，详情 `post_<id>.html`，`<meta ArticleTitle>` 可读；深建规〔2026〕6号 12-14 16:45 挂网。
- **★ 江西** `zjt.jiangxi.gov.cn` 本期须 **http**（https 失败）；详情路径 `/jxszfhcxjst/wjtz/pc/content/content_<id>.html`（雪花 id）。
- **★ 湖南** `zjt.hunan.gov.cn` https **仍 502**（须 http）；12-14 补录 2 件系 8 月旧文（湘建质〔2026〕80号、52号）已收，不计新增。
- **浙江** `jst.zj.gov.cn`：12-14 省级 4 条中 3 条剔除（游线名单、国企工资披露、标准报批稿公示），招投标违法违规案件（第四批）交主代理判——**按第 23 期（09-16 第三批 浙建建发〔2026〕119号）判例计首次**；《绿色市政基础设施评价标准》因章节含给水／排水／防洪／燃气按剔除。
- **杭州** `cxjw.hangzhou.gov.cn`：详情 `col/col1229486199/art/2026/art_<hash>.html`，`ArticleTitle` 可读；杭建科〔2026〕145号 12-14 09:58，2027-03-01 施行。
- **宁波** `zjw.ningbo.gov.cn`：`col/col1229561200/art/2026/art_<hash>.html`；甬建发〔2026〕45号 12-14 09:23，2027-02-01 施行、5 章 25 条。
- **福建** `zjt.fujian.gov.cn`：详情 `zjt.fujian.gov.cn/xxgk/zfxxgkzl/xxgkml/dfxfgzfgzhgfxwj/fdcschgjj/202612/t20261214_7265581.htm`（闽建房函〔2026〕20号，12-14 10:17）。
- **辽宁** `zjt.ln.gov.cn`：`/zjt/tfwj/cswj/2026121410405321614/index.shtml`（好房子 30 个典型案例清单，附件 PDF 逐项列做法）；同前「正文仅一段印发语、条款在附件」。
- **海南** `zjt.hainan.gov.cn`：`/szjt/0407/202612/88f30bfabbfc4d969ae71bbfa4190c1d.shtml`（琼建质监〔2026〕247号，12-14 15:17，印发后 30 日实施）。
- **广东** `zfcxjst.gd.gov.cn`：公告公示 `post_4993249.html`（粤建公告〔2026〕101号 钢螺杆锚桩，12-14 08:42）、`post_4993391.html`（粤建公告〔2026〕102号 地铁装配叠合送审稿，12-14 14:19，延续第 4 期 粤建科商〔2026〕217号）；《绿色市政标准》按市政口径剔除。
- **武汉**（固定信源 zgj.wuhan.gov.cn）：**0 条**；12-14 两条动态新闻剔除；`zcfg.json` 110 条、最新成文 10-12；门户镜像最新 11-06；跟踪《武汉市城市更新项目库管理办法（试行）》征意 11-17 至 12-20（未截止）。
- **烟台**（第 108 期台账实测）：**今日 0 条**；绿建 烟建节科〔2023〕2号 **12-15 起失效**（PDF 原文 12-14 止，零续接）；预制 烟建质安〔2023〕24号 失效 3 天；保租房 烟建住房〔2023〕28号 失效 31 天；公租房运营 烟建住房〔2021〕30号 剩 **5 天**（12-21—2027-02-28 共 70 天空窗）；9号→28号废止→29号（2027-03-01—2032-03-01，无空窗过渡）；物业信用 13号 空窗 533 天、物业招投标 34号 726 天；烟更指发 2号／3号 空窗 1537／1528 天；烟政字〔2021〕66号 公共资源交易目录、以旧换新 6号 剩 16 天；**Q4 目录仍未发**（col43171 424 条、四季度 0 条、Q3 18／28 件）；低效用地实施意见仍停 04-17 征意、逾期未发（`zrzyhghj.yantai.gov.cn` 000，改 `gtj.yantai.gov.cn`）。门户 4 栏／局站 10 栏全量翻至末页（条数 65／63／814／2145／47／1135／772／80／170／20；门户 1088／107／336／424／106）。
- **G 组独立复核**：确认非零新增（7 条）；范围外 43 市均零新增政策件；不可达清单：河北 412、甘肃／青海 412、泰州／连云港／漳州／日照／襄阳 502、合肥 521、成都 412、无锡／扬州等 DNS 000。
- **判重留痕**：13 条全部经 curl 200 ＋ `ArticleTitle`／`<title>` 与报送标题一致核验；历史 107 期 688 条 `ititle` 全文检索无重复；5 条例行 `[!]` 文号碰撞均为跨机关误报（闽建房函〔2026〕20号 vs 2026-20、深建规〔2026〕6号 vs 2026-6、赣建审批〔2026〕58号 vs 2026-58、粤建公告〔2026〕102号 vs 2026-102、粤建公告〔2026〕101号 vs 2026-101）。

### 2026-12-24 期新增／修正（第 113 期实测）

> **本期窗口 24 小时（12-23 07:00—12-24 07:05），8 组并行，收录 21 条（首次 19／多次 0／延续 2）**。住建部 `MakeTime` 由 12-22 20:19:57 推进至 12-23 18:17:22，触发件为 16:11／16:13 两份资质审查公示（建办受理函〔2026〕30／31号），政策发布栏首条仍止 12-21 建办计函〔2026〕312号，本级连续第 2 期零政策件；住建部出口有数次瞬时 `Network is unreachable`，重试 200 完成。

- **★ 烟台新增解析坑（重要）**：门户 `xxgk` 文章页 `<meta PubDate>` 于 **2026-12-23 16:50—16:56 发生 CMS 模板批量迁移**，旧文被刷新出窗口内时间戳——如 烟建住房〔2026〕2号《优化房地产政策措施》PubDate＝12-23 16:56（结构化元数据成文 04-02／发布 04-03）、预制构件续期征意公告 PubDate＝12-23 16:50（col45031 征集时间 12-15～2027-01-15）。**判窗口一律以列表日期＋页面「成文日期／发布日期／征集时间」为准，`<meta PubDate>` 仅作参照**；局站详情页 `<meta PubDate>` 统一显示迁移时间 2026-08-31 10:34 同样不可据以判窗。另 CMS `sxrq` 毫秒时间戳须按 **Asia/Shanghai（UTC+8）** 换算（此前按 UTC 普遍误得早 1 天）。
- **山东**：https 仍 502、http 200；`search.jsp` 本期 `infotypeId` 留空返「共 0 条」，须分别用 `SD1002`（通知公告 2005 条）／`SD1003`（工作动态 1392 条）；详情页 `<meta name="pubdate">` 精确至分，正文「发布日期」同值。
- **江苏**：`POST /module/xxgk/search.jsp` 留空 `infotypeId` 可返 1874 条按日期倒序；详情须带完整浏览器头＋Referer 否则 403；`<meta PubDate>` 精确至分。
- **广东**：本期 https／http 均 200（带浏览器 UA），从「长期不可达」转为间歇可达；列表 `<li><a title><h6>YYYY年MM月DD日</h6>` 内联日期，详情 `<meta ArticleTitle>`／`<meta PubDate>` 精确至分。广州住建新闻栏 `post_*.html` 可用，`gkmlpt` 与 HTTP 通道仍间歇 420。
- **北京**：征意列表与详情走 `/hudong/yonghu/solicit/{list,detail}/zfhcxjsw` 接口，`startTime` 为征集起始日、`subjectName` 为标题，动态页 `<meta ArticleTitle>` 仅为占位符；附件 .wps 为 OLE Word 97-2003，可用 `olefile` 读 `WordDocument` 流按 utf-16-le 解码。
- **福建**：`zxwj` 列表日期（12-22）与详情 `<meta PubDate>`（12-23 10:05）不一致，判窗以详情为准；文号可自同页附件 PDF `P02026....pdf` 核得。
- **湖北**：`zcwj.json` 的 `PUBDATE`（整点）与详情页 `<meta PubDate>`（如 15:10）差 10 分钟，一律以详情为准；征意条款在 `.docx` 附件，解包读 `word/document.xml`。
- **苏州**：详情页 `<meta ArticleTitle>`／`<meta PubDate>` **重复出现三组**，取最后一组（12-23 13:56:41）；须带浏览器 UA＋Referer。
- **山西**：详情页 `<title>` 仅站名，按正文 `<h1>` 核标题；首测 502、重试即 200。
- **漳州**：`jsj.zhangzhou.gov.cn` https 502，须用 http；页面结构化字段「发文字号／发布日期／生成日期」可读。
- **海南**：通知公告读 iframe 内页 `tablist.shtml`；附件扫描 PDF 无文字层须裁图目视。
- **不可达复测**：河北全站 412（第 20 期延续）、陕西 HTTP/HTTPS 超时、甘肃 412／备用域 DNS 000、青海政策栏 412、厦门／泉州／绍兴／唐山／大连／宜昌／绵阳／芜湖／徐州／盐城／淮安／金华／淄博／德州／湘潭／汕头／郑州 DNS 000、合肥 521、泰州／襄阳 502；日照／漳州／聊城／连云港经 http 补救可用；无锡／扬州／常州 `zjj.*` 仍为民族宗教事务局／房地产热力图平台（域名陷阱）。
