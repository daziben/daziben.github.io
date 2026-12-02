# 沈阳鼎资科技有限公司 · 企业官网（静态站）

纯 **HTML5 + Tailwind CSS（预编译）+ 少量原生 JavaScript**，无后端、无数据库、无后台登录、无模型调用接口。
构建产物即为静态文件，可直接部署到 GitHub Pages / Cloudflare Pages。

- 公司全称：沈阳鼎资科技有限公司
- 商务邮箱：9000233@qq.com
- TEL：15940105440

## 一、目录结构

```
dingzi-tech/
├── index.html              首页：定位、7 项核心业务、技术优势、交付流程、案例预览、FAQ
├── solutions.html          产品与解决方案：7 项主营详细图文 + 硬件档位 + 预算组合
├── cases.html              客户案例：6 个行业案例（含占位结构，可替换为真实案例）
├── docs.html               技术文档与 FAQ：环境要求、模型选型、量化、MCP、RAG、数据安全
├── about.html              关于我们：定位、技术实力、服务理念、服务半径
├── contact.html            联系我们：企业信息 + 第三方静态留言表单
├── sitemap.xml             站点地图（6 个页面）
├── robots.txt              抓取规则 + Sitemap 声明
├── favicon.svg             矢量图标（现代浏览器）
├── favicon.ico             兼容图标（16/32/48）
├── README.md               本说明
├── assets/
│   ├── css/tailwind.css    预编译 + 压缩后的样式（约 9.7 KB），线上无需任何构建步骤
│   ├── js/main.js          导航开合、淡入、页脚年份、表单兜底（defer 加载）
│   └── images/             17 个 SVG 图形（Logo、OG 图、业务与案例示意图）
├── src/
│   └── input.css           Tailwind 源文件（仅在需要改样式时使用）
├── tools/
│   ├── gen-images.py       SVG 示意图生成脚本（可选工具，非运行依赖）
│   ├── gen-ico.py          favicon.ico 生成脚本（可选工具，非运行依赖）
│   └── check.py            自检脚本：链接/锚点/唯一 H1/图片 alt/title 去重/sitemap 一致性
└── tailwind.config.js      设计令牌（颜色、字体、间距），仅用于重新编译 CSS
```

## 二、本地运行

任选一种：

```bash
# 方式 1：Python（macOS / Linux 自带）
cd dingzi-tech
python3 -m http.server 8888
# 浏览器打开 http://127.0.0.1:8888

# 方式 2：Node
npx serve .

# 方式 3：直接双击 index.html 也可打开（表单第三方投递需 http 环境）
```

## 三、修改样式（可选）

线上不依赖构建。若要调整颜色或组件，改 `src/input.css` / `tailwind.config.js` 后重新编译：

```bash
cd dingzi-tech
npx -y tailwindcss@3.4.17 -i src/input.css -o assets/css/tailwind.css --minify

# 改样式时边改边编译
npx -y tailwindcss@3.4.17 -i src/input.css -o assets/css/tailwind.css --watch
```

> 必须带 `-i src/input.css`：项目的 `dz-*` 公共样式类定义在该文件中，省略 `-i` 只会编译 Tailwind 默认样式，`dz-card`、`dz-btn-primary` 等类会全部丢失。
> 仓库已附 `package.json`，装好依赖后可直接 `npm run build` / `npm run dev` / `npm run serve` / `npm run check`。

设计令牌集中在 `tailwind.config.js`：`ink`（深色背景）、`mist`（文字灰阶）、`brand`（蓝色强调）。
公共样式类以 `dz-` 前缀定义在 `src/input.css` 的 `@layer components` 中（`dz-container`、`dz-card`、`dz-btn-primary` 等）。

## 四、部署到 GitHub Pages

1. 新建仓库（例如 `dingzi-website`），把 `dingzi-tech/` 目录内的全部文件上传到仓库根目录：
   ```bash
   cd dingzi-tech
   git init
   git add .
   git commit -m "沈阳鼎资科技官网首版"
   git remote add origin https://github.com/<你的账号>/dingzi-website.git
   git branch -M main
   git push -u origin main
   ```
   > 注意：是把这个目录的内容放到仓库根目录，不要把 `dingzi-tech` 这层文件夹也推进去，否则访问路径会变成 `/dingzi-tech/`。
2. 仓库 → **Settings** → **Pages** → Source 选 `Deploy from a branch`，Branch 选 `main` / `root`，保存。
3. 约 1 分钟后访问 `https://<你的账号>.github.io/dingzi-website/`。
4. 绑定自有域名：Settings → Pages → Custom domain 填 `www.dingzikeji.com`，再到域名服务商添加 CNAME 记录（GitHub 会给出目标地址）。

## 五、部署到 Cloudflare Pages（推荐用于国内访问）

1. Cloudflare Dashboard → **Workers & Pages** → **Create** → **Pages** → 连接上面的 GitHub 仓库。
2. Build settings：Framework preset 选 `None`，Build command 留空，Output directory 填 `/`（因为 CSS 已预编译）。
3. 部署后得到 `https://<项目名>.pages.dev`，再在 **Custom domains** 绑定自有域名。
4. 域名 DNS 托管到 Cloudflare 时，把 `www` 记录按 CNAME 指向该 Pages 项目即可。

## 六、上线后必须替换的占位内容

| 位置 | 当前占位 | 需要替换为 |
| --- | --- | --- |
| 全部 HTML 的 `<link rel="canonical">`、`og:url` | `https://www.dingzikeji.com/...` | 真实域名（如 GitHub Pages 地址或自有域名） |
| `sitemap.xml` 中的 `<loc>` | `https://www.dingzikeji.com/...` | 真实域名 |
| `robots.txt` 中的 `Sitemap:` | `https://www.dingzikeji.com/sitemap.xml` | 真实域名 |
| `contact.html` 表单 `action` | `https://formspree.io/f/YOUR_FORMSPREE_ID` | 在 [formspree.io](https://formspree.io) 注册后得到的表单 ID |
| `assets/images/` 中的示意图 SVG | 抽象示意图 | 真实项目照片 / 客户 Logo（替换后请保留关键词 `alt`） |
| `cases.html` | 脱敏示意案例 | 真实案例（企业名称、成效数据） |

> 表单说明：未替换 Formspree ID 时，提交会自动转为 `mailto:` 邮件草稿（发到 9000233@qq.com），因此站点在未配置任何第三方服务时也能正常收集咨询，且全站无后端、无数据库。

## 七、搜索引擎提交与 SEO 说明

已内置的 SEO 处理：

1. 每个页面独立 `title` 与 `description`，自然包含「沈阳 AI 部署 / 沈阳私有大模型 / 沈阳 AI 智能体 / 企业私有知识库 / MCP 智能体 / 本地大模型部署 / 企业 AI 定制 / AI 模型调度 / 沈阳科技建站 / 静态官网定制」。
2. 每页只有 1 个 `<h1>`，`h2` / `h3` 层级连续；正文内容直接写在 HTML 中，不靠脚本渲染。
3. 所有图片带关键词 `alt`，并声明 `width` / `height`，非首屏图片 `loading="lazy"`。
4. `sitemap.xml` + `robots.txt` 位于根目录，页面内声明 `canonical`、Open Graph、JSON-LD（机构信息、面包屑、FAQ）。
5. URL 干净无参数（`solutions.html` / `cases.html` 等），页内锚点用于长尾定位（如 `solutions.html#knowledge-base`）。
6. `docs.html` 集中承接行业长尾问答（FAQ + 技术文档），并在页面中互相内链，形成主题聚簇。

提交步骤：

1. **百度搜索资源平台** <https://ziyuan.baidu.com> → 站点属性 → 验证站点（HTML 文件验证或 CNAME 验证）→ **链接提交** → 粘贴 `sitemap.xml` 地址，同时可手动提交首页 URL。
2. **Google Search Console** <https://search.google.com/search-console> → 添加资源（域名或 URL 前缀）→ 验证 → **sitemap** 提交 `https://你的域名/sitemap.xml`，再用「网址检查」对首页请求索引。
3. **Bing Webmaster Tools** <https://www.bing.com/webmasters> → 添加站点 → 导入 `sitemap.xml`（可直接导入 GSC 站点）。
4. 首页与 `docs.html` 收录后，再逐条提交 `solutions.html`、`cases.html`、`contact.html`。
5. 建议动作：`about.html` 中补上真实注册地址与团队照片；`cases.html` 每 2-4 周补一个真实案例；`docs.html` 的 FAQ 按客户提问持续追加，长尾收录主要来自这里。

## 八、改动后自检

```bash
cd dingzi-tech
python3 -m http.server 8888        # 本地预览：http://127.0.0.1:8888
python3 tools/check.py             # 自检：链接 / 跨页锚点 / 唯一 H1 / alt / title 去重 / sitemap
```

自检脚本会在以下情况报错并返回非 0 退出码：某页出现 0 个或 2 个以上 `h1`、内链或 `#锚点` 失效、图片缺少 `alt` 或宽高、两页 `title` / `description` 重复、`sitemap.xml` 与实际页面不一致。

## 九、合规与禁用项确认

- 全站无模型调用 API、无后台管理、无登录与用户体系、无数据库连接。
- 仅一个第三方依赖：可选的静态表单投递服务（Formspree）。不配置也不影响使用。
- 字体使用系统字体栈，无 Web Font 请求；图标为内联 SVG；图形为矢量文件，总体积小、首屏快。
