# -*- coding: utf-8 -*-
"""舜王服管产品官网生成器：index.html 为首页真源，本脚本生成内页、文章、SEO 四件套。"""
import os
import re
import sys
import json
from datetime import date

ROOT = os.path.dirname(os.path.abspath(__file__))
SKILL_GEN = r"C:\Users\赵保路\AppData\Local\Doubao\User Data\Default\.doubao\agent_mode\workspace\.user_skills\multipage-static-site-kit\assets\generator"
sys.path.insert(0, SKILL_GEN)
from site_core import Site, ANCHOR_MAP  # noqa: E402

BASE = "http://swms.shunking.cn/"
TODAY = "2026-12-14"
ORG = {
    "name": "成都舜王科技有限公司互联网事业部",
    "tel": "400-999-0004",
    "address": "四川省成都市成华区和润路77号",
}
class ActiveSite(Site):
    """生成内页时先清除首页源模板中的当前态，再给目标栏目加高亮。"""
    def nav(self, active):
        h = self.header
        for k, v in ANCHOR_MAP.items():
            h = h.replace('href="%s"' % k, 'href="%s"' % v)
        h = re.sub(r'href="(#[^"]+)"', r'href="index.html\1"', h)
        h = re.sub(r'\s+class="is-current"', "", h)
        if active:
            h = re.sub(r'(<a href="%s")(?=[>\s])' % re.escape(active),
                       r'\1 class="is-current"', h)
        return h

s = ActiveSite(root=ROOT, suffix=" - 舜王服管 - 成都舜王科技有限公司互联网事业部", org=ORG,
               site_name="舜王服管", inner_ref="index.html")

def inner_hero(slides, crumbs):
    crumb = '<p class="crumb">' + s.crumbs_html(crumbs) + '</p>'
    slide_html = []
    for i, (img, title, lead, actions) in enumerate(slides):
        tag = "h1" if i == 0 else "div"
        active = " active" if i == 0 else ""
        slide_html.append(
            f'<div class="hero-slide{active}"><img src="{img}" alt="{title}">'
            f'<div class="wrap"><div class="hero-copy"><{tag} class="page-title">{title}</{tag}>'
            f'<p class="page-lead">{lead}</p><div class="hero-actions">{actions}</div></div></div></div>'
        )
    dots = "".join(
        f'<button type="button" class="{"active" if i == 0 else ""}" data-slide-to="{i}" aria-label="第{i + 1}张"></button>'
        for i in range(len(slides))
    )
    return (
        '<section class="page-hero"><div class="wrap">' + crumb + '</div>'
        '<div class="hero-carousel inner-carousel">' + "".join(slide_html) +
        '<button class="hero-arrow prev" type="button" data-slide-prev aria-label="上一张">‹</button>'
        '<button class="hero-arrow next" type="button" data-slide-next aria-label="下一张">›</button>'
        f'<div class="hero-dots">{dots}</div></div></section>'
    )

def page(fname, title, desc, kw, body, active="", hero_img="assets/screenshots/web/web-overview.png",
         hero_title=None, hero_lead=None, crumbs=None, extra_css="", hero_slides=None):
    crumbs = crumbs or [("网站首页", "index.html")]
    if hero_slides:
        hero = inner_hero(hero_slides, crumbs)
    else:
        hero = s.hero(hero_img, hero_title or title, hero_lead or desc, crumbs)
    result = s.page(fname, title, desc, kw, body, active=active, hero=hero, crumbs=crumbs,
                    extra_css=extra_css, canonical=BASE + fname)
    path = os.path.join(ROOT, fname)
    with open(path, "r", encoding="utf-8") as f:
        html = f.read()
    if 'rel="icon"' not in html:
        html = html.replace("</head>", '<link rel="icon" href="assets/app-icon.png">\n</head>', 1)
        with open(path, "w", encoding="utf-8", newline="\n") as f:
            f.write(html)
    return result

def cta(title="下载舜王服管 APK", lead="下载地址暂定：http://swms.shunking.cn/shunwangmobileserver.apk"):
    return '''<section class="section"><div class="wrap"><div class="cta-band">
      <div><h2>%s</h2><p>%s</p></div>
      <div class="cta-actions"><a class="btn btn-light" href="http://swms.shunking.cn/shunwangmobileserver.apk">下载 APK</a><a class="btn btn-ghost" href="download.html">安装说明</a></div>
    </div></div></section>''' % (title, lead)

def img_card(src, alt, title, desc, anchor=""):
    return f'''<figure class="gallery-item"><a href="{src}" target="_blank" rel="noopener"><img src="{src}" alt="{alt}"></a><figcaption><b>{title}</b><span>{desc}</span></figcaption></figure>'''

# ---------------- 功能特性页 ----------------
features_body = '''
<section class="section feature-overview" id="overview"><div class="wrap">
  <div class="section-head"><span class="kicker">FEATURE OVERVIEW</span><h2>一套手机与网页协同的轻量服务器管理台</h2><p>按现场运维、站点管理、文件处理、环境数据库、备份上云和网络待机六个场景重新组织，先看能力总览，再进入对应操作说明。</p></div>
  <nav class="feature-jump" aria-label="功能分区快捷导航">
    <a href="#mobile">双端协同</a><a href="#sites">网站管理</a><a href="#files">文件管理</a><a href="#env">环境数据库</a><a href="#backup">备份恢复</a><a href="#cloud">上云 CDN</a><a href="#network">网络待机</a>
  </nav>
  <div class="feature-grid">
    <a class="card feature-card" href="#mobile"><span class="icon">📱</span><h3>手机现场运维</h3><p>服务启停、添加网站、FTP 客户端与服务端、待机日志和网络状态，适合现场调试。</p><span class="card-link">查看双端协同 →</span></a>
    <a class="card feature-card" href="#sites"><span class="icon">🌐</span><h3>网站管理</h3><p>域名、端口、默认首页、404、伪静态、HTTPS 证书和网站删除联动清理。</p><span class="card-link">查看网站能力 →</span></a>
    <a class="card feature-card" href="#files"><span class="icon">📁</span><h3>文件管理</h3><p>上传、新建、压缩、解压、移动、复制、重命名和批量替换集中在同一目录窗口。</p><span class="card-link">查看文件能力 →</span></a>
    <a class="card feature-card" href="#env"><span class="icon">🧩</span><h3>环境与数据库</h3><p>PHP 5.2 / 8.5、MariaDB、FTP、phpMyAdmin，支持安装、卸载、修复和重启。</p><span class="card-link">查看环境能力 →</span></a>
    <a class="card feature-card" href="#backup"><span class="icon">🛡️</span><h3>备份恢复</h3><p>网站、数据库、配置和全部备份，支持备份文件管理、删除、清空和 ZIP 导入恢复。</p><span class="card-link">查看备份能力 →</span></a>
    <a class="card feature-card" href="#cloud"><span class="icon">☁️</span><h3>上云与 CDN</h3><p>网站级上云开关、新文件或全部上传、云端文件删除或保留，以及 CDN 路径整理。</p><span class="card-link">查看上云能力 →</span></a>
    <a class="card feature-card" href="#network"><span class="icon">📡</span><h3>DDNS 与网络</h3><p>DNSPod 同步、断网退避确认、联网恢复同步、网络详情和联网次数记录。</p><span class="card-link">查看网络能力 →</span></a>
    <a class="card feature-card" href="screenshots.html#phone"><span class="icon">📟</span><h3>待机与日志</h3><p>横屏待机页展示 IP、CPU、网速、时间、地区、电量、电源模式和实时运行日志。</p><span class="card-link">查看手机截图 →</span></a>
  </div>
</div></section>

<section class="section alt" id="mobile"><div class="wrap">
  <div class="section-head"><span class="kicker">DUAL-END WORKFLOW</span><h2>手机负责现场，网页负责精细管理</h2><p>两端共用同一套站点、文件、数据库和服务配置；手机适合快速操作，电脑浏览器访问 8000 端口适合表单、批量文件和环境管理。</p></div>
  <div class="dual-grid">
    <div class="dual-panel">
      <h3>手机端：现场操作终端</h3>
      <ul><li>白天 / 夜晚模式与服务运行状态展示</li><li>启动或停止全部服务，快速添加网站</li><li>配置 FTP 客户端，启动本机 FTP 服务端</li><li>查看待机锁屏、实时日志、网络和电量状态</li></ul>
      <a class="btn btn-primary" href="screenshots.html#phone">查看手机端截图</a>
    </div>
    <div class="dual-panel">
      <h3>网页端：精细管理控制台</h3>
      <ul><li>网站编辑、HTTPS、伪静态、404 和默认首页配置</li><li>文件上传、解压、移动、复制、重命名和批量替换</li><li>备份恢复、环境中心、phpMyAdmin 和上云 CDN 整理</li><li>总览页展示 CPU、RAM、DISK、NET 等运行指标</li></ul>
      <a class="btn btn-primary" href="screenshots.html#web">查看网页端截图</a>
    </div>
  </div>
  <div class="steps" style="margin-top:28px">
    <div class="step"><h3>安装启动</h3><p>安装 APK，启动手机端服务，确认 8000 端口可访问。</p></div>
    <div class="step"><h3>双端访问</h3><p>手机现场操作，电脑浏览器通过局域网 IP 加 8000 端口进入网页控制端。</p></div>
    <div class="step"><h3>建站传文件</h3><p>添加网站、选择 PHP 环境、上传程序文件并配置域名、伪静态和 HTTPS。</p></div>
    <div class="step"><h3>备份运维</h3><p>定期备份，按需配置 DDNS、上云 CDN、待机日志和网络恢复策略。</p></div>
  </div>
</div></section>

<section class="section" id="sites"><div class="wrap split">
  <div class="split-copy"><span class="kicker">SITE MANAGEMENT</span><h2>网站配置：域名、HTTPS 与伪静态</h2>
  <p>网站编辑页把站点基础、运行环境、安全策略和高级规则放在同一表单中，减少在多个页面之间来回切换。删除网站时会同步处理对应数据库、FTP、目录及全部文件，操作前应先备份。</p>
  <div class="feature-points">
    <div class="feature-point"><b>站点基础</b><span>网站名称、绑定域名、访问端口、默认首页顺序和用户名集中配置。</span></div>
    <div class="feature-point"><b>运行环境</b><span>选择 PHP 版本、MySQL / FTP 统一密码和网站运行目录。</span></div>
    <div class="feature-point"><b>HTTPS 证书</b><span>勾选启用 HTTPS 后显示 SSL 证书 PEM 与 SSL 私钥 PEM 输入框。</span></div>
    <div class="feature-point"><b>404 与伪静态</b><span>支持 404 页面模式、自定义 404 文件路径，伪静态规则输入框左右拉满。</span></div>
  </div>
  <a class="btn btn-primary" href="guide.html#first-site">查看建站步骤</a></div>
  <div class="split-media"><img src="assets/screenshots/web/web-edit-site.png" alt="网页端编辑网站页面"></div>
</div></section>

<section class="section alt" id="files"><div class="wrap split reverse">
  <div class="split-copy"><span class="kicker">FILE MANAGEMENT</span><h2>文件管理：批量操作与目录处理</h2>
  <p>文件管理覆盖日常站点维护所需的上传、新建、压缩、解压、移动、复制、重命名和批量替换。新增文件与新增目录使用弹窗输入，移动目录采用逐层选择方式，并支持新建文件夹。</p>
  <div class="feature-points">
    <div class="feature-point"><b>基础文件操作</b><span>上传文件、新增文件、新增目录、压缩当前目录和解压 ZIP。</span></div>
    <div class="feature-point"><b>批量处理</b><span>批量移动、批量复制、文件重命名和弹窗式批量替换。</span></div>
    <div class="feature-point"><b>目录选择</b><span>移动目标目录选一层显示一层，避免一次性展示完整路径。</span></div>
    <div class="feature-point"><b>列表与解压结构</b><span>文件列表显示修改时间；ZIP 按原结构解压到当前目录，不额外增加同名文件夹。</span></div>
  </div>
  <a class="btn btn-primary" href="screenshots.html#web">查看文件管理截图</a></div>
  <div class="split-media"><img src="assets/screenshots/web/web-batch-replace.png" alt="网页端批量替换界面"></div>
</div></section>

<section class="section" id="env"><span id="ftp" class="anchor-target"></span><div class="wrap split">
  <div class="split-copy"><span class="kicker">ENVIRONMENT &amp; DATABASE</span><h2>环境中心：PHP、数据库与 FTP</h2>
  <p>环境中心用于管理网站运行依赖和数据库工具。PHP 5.2.17 与 PHP 8.5 可分别服务老站点和新站点，其他版本可通过统一下载地址或本地安装包导入。</p>
  <div class="feature-points">
    <div class="feature-point"><b>PHP 版本</b><span>保留 PHP 5.2 / 8.5，其他版本支持下载、安装和本地包导入。</span></div>
    <div class="feature-point"><b>数据库管理</b><span>MariaDB 与 phpMyAdmin 配合，便于建库、导入导出和数据检查。</span></div>
    <div class="feature-point"><b>FTP 客户端与服务端</b><span>手机端可连接远程 FTP，也可启动本机 FTP 服务端用于局域网传输。</span></div>
    <div class="feature-point"><b>服务状态</b><span>安装、卸载、修复、重启和运行状态分别展示，避免把未安装与运行中混淆。</span></div>
  </div>
  <a class="btn btn-primary" href="download.html">下载安装包</a></div>
  <div class="split-media"><img src="assets/screenshots/web/web-env.png" alt="环境中心界面"></div>
</div></section>

<section class="section alt" id="backup"><div class="wrap split reverse">
  <div class="split-copy"><span class="kicker">BACKUP &amp; RECOVERY</span><h2>备份恢复：文件、数据库与配置</h2>
  <p>备份与恢复界面覆盖网站、数据库、配置和全部备份。备份列表显示真实文件大小和备份时间，支持删除单个备份、清空全部备份以及导入 ZIP 恢复。</p>
  <div class="feature-points">
    <div class="feature-point"><b>备份范围</b><span>网站备份、数据库备份、配置备份和全部备份。</span></div>
    <div class="feature-point"><b>文件列表</b><span>按 KB、MB、GB 正确显示大小，并展示备份时间。</span></div>
    <div class="feature-point"><b>恢复导入</b><span>导入 ZIP 恢复，恢复前建议保留当前站点和数据库副本。</span></div>
    <div class="feature-point"><b>清理操作</b><span>删除单个备份与清空全部备份均有明确入口，避免误删。</span></div>
  </div>
  <a class="btn btn-primary" href="article-18.html">阅读备份恢复说明</a></div>
  <div class="split-media"><img src="assets/screenshots/web/web-backup.png" alt="备份与恢复界面"></div>
</div></section>

<section class="section" id="cloud"><div class="wrap split">
  <div class="split-copy"><span class="kicker">CLOUD CDN</span><h2>上云服务：网站级 CDN 与云端策略</h2>
  <p>每个网站可单独开启上云。启用后可选择新文件上传或全部上传；取消勾选时可选择删除云端文件或保留云端文件，操作过程保留进度和逐个文件日志。</p>
  <div class="feature-points">
    <div class="feature-point"><b>网站级开关</b><span>网站编辑页提供与用户名输入框同风格的上云盒子和立即操作入口。</span></div>
    <div class="feature-point"><b>上传策略</b><span>启用时弹窗确认新文件上传或全部上传，避免一次性覆盖不确定范围。</span></div>
    <div class="feature-point"><b>取消策略</b><span>取消勾选后可删除云端文件、保留云端文件或退出弹窗。</span></div>
    <div class="feature-point"><b>CDN 路径</b><span>按云端访问域名、云端目录名、目录名和 CDN 路径替换网站资源地址，默认排除 e 目录。</span></div>
  </div>
  <a class="btn btn-primary" href="article-29.html">阅读上云配置说明</a></div>
  <div class="split-media"><img src="assets/screenshots/web/web-cloud.png" alt="上云与 CDN 设置界面"></div>
</div></section>

<section class="section alt" id="network"><span id="standby" class="anchor-target"></span><div class="wrap split reverse">
  <div class="split-copy"><span class="kicker">NETWORK &amp; STANDBY</span><h2>网络待机：DDNS、状态与实时日志</h2>
  <p>DDNS 支持 DNSPod 与自定义 HTTP 更新，服务端每小时同步一次，重新联网成功后也会执行同步。待机页把网络、设备、电源和日志集中在横屏界面中。</p>
  <div class="feature-points">
    <div class="feature-point"><b>DDNS 同步</b><span>支持手动立即更新、每小时自动同步和联网恢复后同步。</span></div>
    <div class="feature-point"><b>断网退避</b><span>断网后先每分钟确认，10 次后改为每 10 分钟，再 10 次后改为每小时。</span></div>
    <div class="feature-point"><b>待机状态</b><span>显示 IP、型号、电量、充电或省电模式、CPU、网速、时间和地区。</span></div>
    <div class="feature-point"><b>日志与横屏</b><span>实时运行日志逐个呈现操作步骤；横屏上部占 4 成、下部占 6 成，时间居左。</span></div>
  </div>
  <a class="btn btn-primary" href="article-21.html">阅读 DDNS 说明</a></div>
  <div class="split-media"><img src="assets/screenshots/phone/phone-standby.png" alt="手机待机锁屏页"></div>
</div></section>
''' + cta()


# ---------------- 截图页 ----------------
phone_shots = [
("phone-home-day.png","手机端白天主界面","服务启动状态与主要入口"),
("phone-home-night.png","手机端夜晚主界面","深色界面与服务状态"),
("phone-standby.png","锁屏待机页","IP、CPU、网速、时间与日志"),
("phone-service-start.png","服务启动状态","全部服务运行中的界面"),
("phone-service-stop.png","服务停止状态","服务停止后的界面"),
("phone-ftp-client.png","FTP 客户端","远程 FTP 连接配置"),
("phone-ftp-server.png","FTP 服务器","本机 FTP 服务状态"),
("phone-add-site.png","添加网站","手机端新增网站弹窗"),
]
web_shots = [
("web-overview.png","网页端总览","CPU、RAM、DISK、NET 与站点概览"),
("web-sites.png","网站列表","网站列表与新增表单"),
("web-ftp.png","FTP 服务端","网页端 FTP 状态"),
("web-edit-site.png","编辑网站整页","网站基础、安全与高级设置"),
("web-https.png","HTTPS 证书配置","SSL 证书 PEM 与私钥 PEM"),
("web-cloud-enable.png","启用上云确认","新文件上传或全部上传"),
("web-cloud-disable.png","取消上云确认","删除云端文件或保留云端文件"),
("web-file-edit.png","文件编辑页","在线编辑文本文件"),
("web-new-file.png","新增文件弹窗","输入文件名后创建"),
("web-new-dir.png","新增目录弹窗","输入目录名后创建"),
("web-batch-replace.png","批量替换弹窗","查找与替换内容"),
("web-move.png","批量移动弹窗","逐层选择目标目录"),
("web-copy.png","批量复制弹窗","复制到目标目录"),
("web-rename.png","文件重命名","内联修改文件名"),
("web-settings.png","服务器设置","IP 显示、服务与基础设置"),
("web-ddns.png","DDNS 设置","服务商、域名与更新参数"),
("web-cloud.png","上云与 CDN 设置","云服务商与对象前缀配置"),
("web-backup.png","备份与恢复","备份文件和导入恢复"),
("web-env.png","环境中心","PHP、数据库、FTP 与 phpMyAdmin"),
("web-php.png","PHP 版本安装","下载或本地导入 PHP 版本"),
("web-phpmyadmin.png","phpMyAdmin","数据库管理入口"),
("web-night.png","夜晚模式总览","黑白灰阶监控配色"),
("web-site-front.png","网站前台","测试站点访问效果"),
("web-css-dir.png","CSS 子目录","子目录文件浏览"),
]
screenshots_body = '''
<section class="section"><div class="wrap">
  <div class="section-head"><span class="kicker">PHONE SCREENSHOTS</span><h2 id="phone">手机端界面截图</h2><p>覆盖白天、夜晚、待机、服务状态、FTP 与添加网站等主要页面。点击图片可查看原图。</p></div>
  <div class="gallery-grid">%s</div>
</div></section>
<section class="section alt"><div class="wrap">
  <div class="section-head"><span class="kicker">WEB SCREENSHOTS</span><h2 id="web">网页控制端截图</h2><p>覆盖总览、网站、文件、FTP、HTTPS、上云、备份、环境、DDNS、phpMyAdmin 和夜晚模式。点击图片可查看原图。</p></div>
  <div class="gallery-grid">%s</div>
</div></section>
''' % ("".join(img_card("assets/screenshots/phone/"+a,b,b,c) for a,b,c in phone_shots),
       "".join(img_card("assets/screenshots/web/"+a,b,b,c) for a,b,c in web_shots)) + cta()

# ---------------- 下载页 ----------------
download_body = '''
<section class="section"><div class="wrap download-hero">
  <div><span class="kicker" style="color:var(--blue2);font-weight:900;font-size:13px">DOWNLOAD</span><h2 style="font-size:32px;line-height:1.35;margin:10px 0 14px">下载舜王服管 APK</h2>
  <p style="color:var(--muted)">下载地址暂定：<a href="http://swms.shunking.cn/shunwangmobileserver.apk">http://swms.shunking.cn/shunwangmobileserver.apk</a>。安装后桌面名称为“舜王服管”，应用名称为“舜王服务器管理系统手机版”。</p>
  <div class="hero-actions" style="margin-top:22px"><a class="btn btn-primary" href="http://swms.shunking.cn/shunwangmobileserver.apk">立即下载 APK</a><a class="btn btn-light" href="guide.html" style="border:1px solid var(--line)">查看安装指南</a></div></div>
  <div class="download-card"><h2>安装包信息</h2><div class="download-meta">
    <div><b>产品名称</b><span>舜王服务器管理系统手机版</span></div><div><b>桌面名称</b><span>舜王服管</span></div>
    <div><b>包名</b><span>com.shunwang.htmlrunner</span></div><div><b>下载地址</b><span>swms.shunking.cn</span></div>
  </div><p style="color:var(--muted);font-size:13px">当前下载地址为暂定地址，正式发布时如更换域名或版本号，以本页更新为准。</p></div>
</div></section>
<section class="section alt"><div class="wrap"><div class="prose">
  <h2>系统要求</h2><div class="table-wrap"><table class="data-table"><tbody>
  <tr><th>项目</th><th>建议</th></tr><tr><td>操作系统</td><td>Android 8.1 及以上版本，具体兼容性以实际安装包为准</td></tr><tr><td>设备架构</td><td>当前构建面向 arm64-v8a 设备，其他架构需使用对应构建包</td></tr><tr><td>网络</td><td>首次启动建议连接稳定 Wi-Fi；网页控制端默认通过局域网 IP 的 8000 端口访问</td></tr><tr><td>存储</td><td>PHP、MariaDB、phpMyAdmin 等运行时会占用额外空间，建议预留充足存储</td></tr><tr><td>权限</td><td>按系统提示授予存储、网络、通知、后台运行等必要权限</td></tr>
  </tbody></table></div>
  <h2>安装步骤</h2><ol><li>在安卓手机浏览器中打开下载地址，下载 APK 文件。</li><li>下载完成后点击 APK，按系统提示允许“安装未知来源应用”。</li><li>安装完成后在桌面找到“舜王服管”并打开。</li><li>首次启动时允许必要权限，等待运行环境解压或初始化。</li><li>进入主界面后启动全部服务，再用手机或电脑浏览器访问控制端。</li></ol>
  <h2>首次访问控制端</h2><p>在手机主界面查看当前局域网 IP，例如 http://192.168.x.x:8000/。手机本机可直接访问，同一局域网内的电脑也可通过该地址打开网页控制端。若无法访问，请先确认服务已启动、手机与电脑处于同一网络、防火墙未拦截 8000 端口。</p>
  <h2>安装常见问题</h2><div class="faq-item"><h3>提示“禁止安装未知来源应用”怎么办？</h3><p>进入系统设置中的应用安装权限页面，允许当前浏览器或文件管理器安装未知应用，然后重新点击 APK。</p></div>
  <div class="faq-item"><h3>安装后桌面名称是什么？</h3><p>桌面名称为“舜王服管”，应用详情中的名称为“舜王服务器管理系统手机版”。</p></div>
  <div class="faq-item"><h3>为什么安装包较大？</h3><p>安装包内置或携带 PHP、MariaDB、FTP、phpMyAdmin 等运行组件，用于在手机端提供本地服务能力，因此体积大于普通工具类 APP。</p></div>
  <div class="faq-item"><h3>公网访问是否可以直接使用？</h3><p>局域网访问可直接使用；公网访问还需要路由器端口映射、防火墙、DDNS、安全密码和 HTTPS 等配置。双层 NAT 环境下还需先解决上级路由或光猫端口转发问题。</p></div>
</div></div></section>''' + cta()

# ---------------- 指南页 ----------------
guide_body = '''
<section class="section"><div class="wrap"><div class="prose">
<h2>快速开始</h2>
<p>本指南面向首次使用舜王服管的用户，按“安装、启动、访问、建站、备份、网络”的顺序完成基础配置。界面文案可能随版本更新微调，操作逻辑以实际页面为准。</p>
<h2 id="first-site">一、安装并启动服务</h2><ol><li>从 <a href="download.html">下载安装页</a> 获取 APK 并安装。</li><li>打开“舜王服管”，授予存储、网络和后台运行所需权限。</li><li>在主界面点击启动全部服务，等待 PHP、MySQL、FTP 等组件进入运行状态。</li><li>在手机主界面查看局域网 IP，使用浏览器访问 8000 端口。</li></ol>
<h2>二、进入网页控制端</h2><p>手机浏览器访问本机 8000 端口，或在同一 Wi-Fi 下用电脑浏览器访问手机 IP 的 8000 端口。网页端适合编辑网站、管理文件、配置 HTTPS、处理备份和安装环境。</p>
<h2>三、添加第一个网站</h2><ol><li>进入“网站”页面，点击新增网站。</li><li>填写网站名称、绑定域名、访问端口和用户名。</li><li>选择运行环境，例如 PHP 5.2 或 PHP 8.5。</li><li>设置 MySQL/FTP 统一密码，记录好数据库与 FTP 信息。</li><li>选择默认首页顺序、404 页面模式和伪静态规则。</li><li>保存后进入文件管理上传程序，或使用手机端“添加网站”快速创建。</li></ol>
<h2>四、上传和管理文件</h2><p>在文件管理中进入网站目录，可上传文件、新增文件或目录、压缩当前目录、解压 ZIP、重命名、移动、复制和批量替换。移动目录时逐层选择目标位置；ZIP 解压会按原结构进入当前目录。</p>
<h2>五、配置 DDNS 与外网访问</h2><p>在服务器设置或 DDNS 设置中选择服务商，填写域名、记录类型、API 凭证等信息。服务端默认每小时同步一次，也可手动立即更新；联网恢复后会自动尝试同步。公网访问还需在路由器或光猫上配置端口映射，并确认运营商网络是否提供公网 IPv4。</p>
<h2>六、开启备份与上云</h2><p>重要站点建议先创建全部备份，再进行文件批量替换、删除网站或上云整理。网站级上云支持单独开关：启用时选择新文件上传或全部上传；取消时可选择删除云端文件或保留云端文件。</p>
<h2>七、日常检查清单</h2><ul><li>服务状态：PHP、MariaDB、FTP、phpMyAdmin 是否正常。</li><li>备份状态：最近一次备份时间、文件大小和恢复包是否可导入。</li><li>网络状态：外网 IP、内网 IP、DDNS 更新结果和联网次数。</li><li>站点状态：域名、端口、HTTPS 证书、伪静态和 404 页面。</li><li>安全状态：默认密码是否修改、FTP 是否限制来源、公网端口是否最小化开放。</li></ul>
<div class="note">删除网站会联动删除数据库、FTP、目录及全部文件；执行前务必确认已有可用备份。上云删除云端文件同样属于外部副作用，取消勾选时应谨慎选择。</div>
<p>更多说明可阅读 <a href="articles.html">资讯文章</a>，或查看 <a href="screenshots.html">界面截图</a>。</p>
</div></div></section>''' + cta()

# ---------------- 关于页 ----------------
about_body = '''
<section class="section"><div class="wrap split">
  <div class="split-copy"><span class="kicker" style="color:var(--blue2);font-weight:900;font-size:13px">ABOUT</span><h2>成都舜王科技有限公司互联网事业部</h2>
  <p>舜王服管由成都舜王科技有限公司互联网事业部提供，产品面向安卓手机轻量服务器、个人站点、小型网站和现场运维场景。我们将手机端服务管理与网页端精细控制结合，覆盖建站、文件、数据库、FTP、DDNS、备份、上云与环境管理。</p>
  <ul class="check-list"><li>产品名称：舜王服务器管理系统手机版</li><li>桌面名称：舜王服管</li><li>下载地址：http://swms.shunking.cn/shunwangmobileserver.apk</li><li>服务热线：400-999-0004</li><li>办公地址：四川省成都市成华区和润路77号</li></ul>
  <a class="btn btn-primary" href="download.html">下载产品</a></div>
  <div class="split-media"><img src="assets/app-icon.png" alt="舜王服管应用图标" style="max-width:320px;margin:0 auto"></div>
</div></section>
<section class="section alt"><div class="wrap"><div class="prose">
<h2>资质与备案信息</h2><div class="table-wrap"><table class="data-table"><tbody>
<tr><th>增值电信业务许可牌照</th><td>川B2-20240767</td></tr>
<tr><th>ICP 备案</th><td><a href="https://beian.miit.gov.cn/" target="_blank" rel="noopener">蜀ICP备16023211号</a></td></tr>
<tr><th>公安备案</th><td><a href="https://beian.mps.gov.cn/" target="_blank" rel="noopener">川公网安备 51010802000011号</a></td></tr>
<tr><th>工商网备</th><td>川工商网备 51010820160425082720</td></tr>
<tr><th>版权信息</th><td>© 2015-2026 成都舜王科技有限公司互联网事业部 · 版权所有</td></tr>
</tbody></table></div>
<h2>产品使用边界</h2><p>舜王服管可用于管理用户自有或已获授权的服务器、网站、文件和数据库。公网部署时，用户应自行负责账号密码、防火墙、端口映射、HTTPS 证书、数据备份和合规使用。产品截图来自实际运行界面，功能会随版本迭代持续调整。</p>
</div></div></section>''' + cta()

# ---------------- 文章数据 ----------------
ARTICLES = [
("article-01","舜王服管是什么：安卓手机变身轻量服务器管理终端","产品入门","舜王服管是舜王服务器管理系统手机版的桌面名称，把安卓手机作为轻量服务器和现场运维终端，同时提供手机原生界面与网页控制端。",["手机端可启停服务、查看状态、配置 FTP 和添加网站","网页端通过 8000 端口提供表单、文件和备份等精细操作","适合个人站点、测试环境、现场调试和小型网站维护","当前下载地址为 swms.shunking.cn 下的 APK 暂定地址"],["下载 APK 并安装","打开舜王服管并启动全部服务","查看手机局域网 IP","用浏览器访问 8000 端口"],"首次使用前建议先完成备份、记录局域网 IP，并确认手机与电脑处于同一网络。"),
("article-02","手机端与网页端如何协同管理网站","双端协同","手机端适合快速查看和现场操作，网页端适合长时间编辑表单、批量处理文件和管理复杂配置，两端共用同一套服务数据。",["手机端：服务启停、添加网站、FTP、待机日志","网页端：网站编辑、文件管理、备份、环境和 DDNS","手机现场发现问题后，可立即用电脑网页端深入处理","网页端截图与手机端截图均来自实际产品界面"],["在手机主界面启动服务","在电脑浏览器访问手机 IP 的 8000 端口","在网页端完成网站和文件配置","回到手机待机页查看运行日志"],"不要同时在两端执行删除网站、清空备份等高危操作，避免状态交叉。"),
("article-03","首次安装舜王服管后的服务启动顺序","安装初始化","首次安装后应先完成权限授予和运行环境初始化，再启动 PHP、数据库、FTP 等服务，最后访问网页控制端。",["授予存储、网络、通知和后台运行权限","等待 PHP、MariaDB、phpMyAdmin 等组件准备完成","先启动全部服务，再检查各组件状态","通过手机局域网 IP 加 8000 端口访问控制端"],["打开舜王服管","点击启动全部服务","查看服务状态是否正常","浏览器访问 http://手机IP:8000/"],"若服务启动失败，先查看手机存储空间、权限和实时日志，再尝试重启服务。"),
("article-04","如何在手机上添加第一个 PHP 网站","网站管理","手机端添加网站适合快速创建站点，网页端编辑页则提供域名、端口、运行环境、密码、404、伪静态和 HTTPS 等完整配置。",["填写网站名称、绑定域名和访问端口","选择 PHP 5.2 或 PHP 8.5 等运行环境","设置用户名和 MySQL/FTP 统一密码","保存后上传程序文件并配置默认首页"],["进入添加网站弹窗","填写基础信息与运行环境","确认站点目录和端口","保存并在文件管理中上传程序"],"网站端口应避免与已有服务冲突；绑定域名未配置 DNS 时，可先通过 IP 加端口访问测试。"),
("article-05","网站编辑页字段逐项说明","网站管理","网站编辑页把常用字段按行组织：第一行是网站名称、绑定域名、访问端口；第二行是用户名、运行环境和统一密码；第三行是 404 与自定义路径。",["网站名称用于后台识别，不直接决定访问域名","绑定域名用于站点匹配，多个域名应按实际配置填写","访问端口决定本机监听端口，修改后需同步访问地址","运行环境决定 PHP 版本和兼容策略","MySQL/FTP 统一密码便于建站时同步初始化"],["先填写名称、域名和端口","再选择运行环境与账号密码","最后配置 404、首页、伪静态和 HTTPS","保存后检查站点前台与数据库连接"],"修改端口、域名或密码后，应同步更新外部访问地址和程序配置文件。"),
("article-06","绑定域名、端口与运行环境怎么选","网站配置","域名用于访问匹配，端口用于服务监听，运行环境决定 PHP 版本；三者共同决定网站能否被正确访问和运行。",["本地测试可使用 IP 加端口","正式域名应先完成 DNS 解析和端口或反向代理配置","老程序可优先选择 PHP 5.2，新程序按兼容性选择 PHP 8.5","运行环境切换前应备份站点文件和数据库"],["确认程序要求的 PHP 版本","选择不冲突的端口","填写已解析或计划解析的域名","保存后访问前台和后台验证"],"不要在未备份的情况下直接切换生产站点 PHP 版本，避免扩展或语法不兼容。"),
("article-07","MySQL/FTP 统一密码的作用与修改注意","数据库与FTP","统一密码用于建站时同步初始化数据库和 FTP 账号，便于新手完成站点创建，但正式环境仍应按最小权限原则管理。",["建站时自动创建或关联数据库账号","FTP 账号可用于上传站点文件","修改密码后需同步更新网站配置文件","数据库密码不应在公开截图或日志中展示"],["在网站编辑页设置统一密码","保存后记录到安全的密码管理工具","修改密码后更新程序配置","使用 FTP 客户端验证连接"],"截图分享前应脱敏密码、AccessKey、SecretKey 和服务器地址等敏感信息。"),
("article-08","网站删除时如何同步清理数据库、FTP 和文件","网站删除","删除网站不是只移除列表记录，系统会联动处理对应数据库、FTP、目录及全部文件，因此执行前必须确认备份。",["删除网站会清理站点目录和全部文件","关联数据库与 FTP 账号会同步处理","删除操作通常不可直接恢复","备份文件应保存在独立存储位置"],["先创建网站、数据库和配置备份","确认备份 ZIP 可下载或可导入","核对网站名称、目录和数据库","再执行删除并检查残留目录"],"如果只是暂时下线，应优先停用或重命名站点，而不是直接删除。"),
("article-09","手机端 FTP 客户端配置与使用","FTP客户端","手机端 FTP 客户端可保存远程连接配置，用于连接服务器、上传下载文件和维护站点目录。",["填写主机地址、端口、用户名和密码","可配置远程目录与被动模式","适合现场上传补丁、日志或备份文件","连接失败时先检查网络、端口和账号密码"],["打开 FTP 客户端","新增连接并填写参数","保存后点击连接","进入目录执行上传或下载"],"公网 FTP 应使用强密码并限制来源 IP，必要时改用 SFTP 或 VPN 管理。"),
("article-10","手机端 FTP 服务端端口、账号与安全建议","FTP服务端","手机端可启动 FTP 服务端，默认端口为 2121，便于同一局域网内的电脑连接手机站点目录。",["默认端口 2121，避免与常见 21 端口冲突","服务端运行时可查看状态和账号信息","局域网传输速度受 Wi-Fi 和手机存储影响","公网开放前必须评估端口映射和密码安全"],["进入 FTP 服务器页面","启动服务并确认端口","在电脑 FTP 工具中填写手机 IP 和 2121 端口","连接后进入 wwwroot 或站点目录"],"不要把 FTP 服务直接暴露到不可信网络而不做密码和来源限制。"),
("article-11","网页端文件管理工具栏使用指南","文件管理","文件管理工具栏集中提供上传、新增文件、新增目录、压缩当前目录和批量替换等操作，适合在电脑上高效维护站点文件。",["上传文件用于把本地文件放入当前目录","新增文件和新增目录采用弹窗输入","压缩当前目录用于打包备份或下载","批量替换适合修改模板、配置和静态文本"],["进入网站文件目录","选择目标目录","点击对应工具按钮","在弹窗中填写文件名或替换内容"],"批量替换前应先压缩备份当前目录，避免误替换无法回退。"),
("article-12","新增文件、新增目录与批量替换的操作边界","文件操作","新增文件用于创建文本或配置文件，新增目录用于组织站点结构，批量替换则面向多个文件中的文本内容，三者操作对象不同。",["新增文件需要填写完整文件名和扩展名","新增目录只创建文件夹，不创建同名文件","批量替换应明确查找内容、替换内容和范围","替换完成后应抽查关键配置和页面"],["先进入目标目录","点击新增文件或新增目录","批量替换前确认范围","执行后打开文件或网站前台验证"],"不要对二进制图片、压缩包或数据库文件执行文本批量替换。"),
("article-13","文件移动、复制与逐层选择目录","文件移动","移动文件时不直接展示完整路径，而是选一层显示一层，减少长路径干扰；复制操作则保留原文件并在目标目录生成副本。",["移动弹窗按目录层级逐级进入","可在选择过程中新建文件夹","复制适合保留原件并部署到另一个目录","移动前应确认目标目录和同名文件处理方式"],["勾选文件或目录","点击移动或复制","逐层选择目标目录","确认后查看操作结果"],"跨站点移动文件后，应同步检查网站配置、资源路径和数据库引用。"),
("article-14","ZIP 压缩与按原结构解压到当前目录","压缩解压","压缩当前目录可生成 ZIP 包；解压时按压缩包原结构恢复到当前目录，不再额外增加同名文件夹。",["压缩前确认目录中没有超大临时文件","解压前确认当前目录就是目标位置","原结构解压可保留子目录层级","解压覆盖同名文件前应先备份"],["进入要压缩的目录","点击压缩当前目录","在压缩包对应位置点击解压","等待解压完成并检查目录结构"],"如果 ZIP 内包含顶层目录，解压后仍会保留该顶层目录，这是压缩包自身结构决定的。"),
("article-15","文件重命名与批量操作注意事项","文件管理","重命名和批量操作会改变文件路径，可能影响网站链接、配置引用和缓存，执行前应确认依赖关系。",["重命名前检查页面链接和程序引用","批量移动、复制、删除前先勾选目标文件","批量操作完成后刷新文件列表","重要文件先压缩备份"],["在文件列表中找到目标文件","点击重命名或批量操作","确认新名称和目标目录","执行后检查网站前台与后台"],"修改 index.php、配置文件或静态资源名时，应同步更新默认首页和引用路径。"),
("article-16","备份与恢复：网站、数据库、配置和全部备份","备份恢复","备份功能区分网站文件、数据库、配置和全部备份，用户可按恢复目标选择备份类型。",["网站备份主要保存站点文件","数据库备份保存 MySQL/MariaDB 数据","配置备份保存面板和站点配置","全部备份适合完整迁移或灾备"],["进入备份与恢复页面","选择备份类型","等待备份生成并查看大小","需要恢复时导入对应 ZIP"],"备份文件应复制到手机外部存储、电脑或云端，不能只保存在同一台手机中。"),
("article-17","备份文件删除、清空与导入恢复流程","备份管理","备份文件列表支持删除单个文件和全部清空，导入恢复则通过 ZIP 包把备份内容恢复到当前环境。",["删除单个备份前确认不再需要","全部清空会移除列表中的备份文件","导入恢复应选择正确的 ZIP 文件","恢复前建议先备份当前状态"],["进入备份与恢复弹窗","选择删除或清空","确认操作","需要恢复时点击导入并选择 ZIP"],"恢复覆盖可能影响当前站点，建议先在测试站点验证备份包完整性。"),
("article-18","环境中心：PHP 5.2、PHP 8.5、MariaDB、FTP 与 phpMyAdmin","环境中心","环境中心集中管理运行时组件，PHP 5.2.17 与 PHP 8.5 可满足不同年代程序和新程序的兼容需求。",["PHP 5.2 适合老旧 PHP 程序兼容","PHP 8.5 适合较新的项目和语法","MariaDB 提供数据库服务","phpMyAdmin 用于网页化数据库管理","FTP 组件用于文件传输"],["打开环境中心","查看已安装和未内置组件","选择需要的版本或服务","执行安装、卸载、修复或重启"],"卸载 PHP 或数据库前应确认没有站点依赖，并先完成备份。"),
("article-19","PHP 版本下载、自定义安装与本地包导入","环境安装","未内置的 PHP 版本可通过统一配置的下载地址获取，也支持本地安装包导入，安装后进入已安装列表。",["下载地址由系统统一配置，减少手工填写","下载完成后可执行安装","本地导入适合离线或自定义运行包","安装失败时查看日志、存储空间和架构兼容性"],["进入环境中心","找到目标 PHP 版本","点击下载或安装","等待完成并在网站运行环境中选择"],"当前构建面向 arm64-v8a 设备，其他架构应使用匹配的运行包。"),
("article-20","phpMyAdmin 打不开或连接丢失的排查思路","数据库管理","phpMyAdmin 提示连接丢失时，应先检查数据库服务、PHP 运行环境、端口和浏览器缓存，再查看服务日志。",["确认 MariaDB 服务处于运行状态","确认 PHP 版本和 phpMyAdmin 组件已安装","刷新页面或更换浏览器测试","检查数据库账号密码和端口配置","查看环境中心服务状态与实时日志"],["打开环境中心检查 MariaDB","重启数据库或 phpMyAdmin 相关服务","重新进入 phpMyAdmin","若仍失败，导出日志并核对版本兼容性"],"不要在未备份数据库的情况下反复卸载或重装数据库组件。"),
("article-21","DDNS 配置 DNSPod 与每小时同步机制","DDNS","DDNS 用于把动态公网 IP 绑定到域名，服务端每小时同步一次，也支持手动立即更新和联网恢复后自动同步。",["选择 DNSPod 或自定义 HTTP 更新","填写主域名、子域名、记录类型和 API 凭证","服务端定时检查并更新解析","手动更新结果以结构化状态展示"],["进入 DDNS 设置","选择服务商并填写参数","保存后点击立即更新","查看更新成功或失败原因"],"DDNS 成功只代表域名解析更新，外网访问还依赖路由器端口映射、防火墙和运营商网络。"),
("article-22","断网恢复后为什么会自动同步 DDNS","网络恢复","网络中断后系统会按退避策略确认连接，恢复联网成功后会触发 DDNS 同步，减少动态 IP 变化后域名未更新的时间。",["断网后先每分钟确认一次","连续 10 次后改为每 10 分钟确认","再连续 10 次后改为每小时确认","联网成功后显示网络详情和联网次数"],["保持 DDNS 配置已保存","断网后观察日志中的确认记录","恢复网络后查看 DDNS 更新结果","必要时手动点击立即更新"],"若手机长期处于无网络环境，恢复后首次同步可能需要等待当前检测周期结束。"),
("article-23","外网 IP、内网 IP 显示开关与待机页刷新","IP显示","服务器设置中的外网 IP 和内网 IP 显示开关会影响待机页展示，外网 IP 位于第一行，内网地址位于第二行。",["外网 IP 用于判断当前公网出口地址","内网 IP 用于局域网访问控制端","关闭显示后网页端和手机锁屏端应同步生效","待机页还可显示地区、时间、CPU 和网速"],["进入服务器设置","开启或关闭外网、内网 IP 显示","保存设置","回到锁屏待机页查看结果"],"外网 IP 可能由运营商 NAT 分配，不等于路由器 WAN 口地址，也不代表可直接公网访问。"),
("article-24","路由器端口映射与外网 8000 端口访问排查","外网访问","通过外网 IP 的 8000 端口无法访问时，应依次排查手机服务、局域网访问、路由器端口映射、双层 NAT 和运营商限制。",["先在手机本机和同一 Wi-Fi 下访问 8000 端口","确认手机服务已启动且监听地址正确","在路由器中配置外部端口到手机内网 IP 的映射","检查光猫或上级路由是否存在双层 NAT","确认运营商是否提供公网 IPv4"],["手机浏览器访问 127.0.0.1:8000","电脑访问手机局域网 IP:8000","登录路由器检查端口映射","使用外网网络或手机流量测试"],"不要在未确认安全策略的情况下把管理端口直接暴露到公网，应配合强密码、HTTPS 和来源限制。"),
("article-25","待机锁屏页横屏布局与实时日志阅读","待机页","横屏待机页分为上下两部分，上部占四成，展示名称、型号、IP、CPU、网速和时间；下部占六成，展示实时运行日志。",["上部左侧显示产品名称和设备型号","上部右侧显示 IP、CPU、网速和时间","下部实时滚动服务与网络日志","日志区不显示多余滚动条，滚动体验更顺滑"],["将手机横屏放置","进入锁屏待机页","查看上部状态信息","在下半部阅读实时日志"],"日志中的密码、密钥和内网地址分享前应脱敏。"),
("article-26","手机息屏双击常亮、最低亮度与省电模式说明","待机与省电","息屏状态双击可切换为常亮，再次双击切换到最低亮度；省电模式按钮可进入系统省电设置，具体能力受安卓版本和厂商限制。",["双击屏幕在常亮与最低亮度之间切换","省电模式采用手动确认方式，点击后弹出设置入口","超级省电按钮位于白天模式旁边","进入超级省电后待机状态显示仍以实际状态为准"],["在息屏待机页双击屏幕","再次双击切换亮度","点击省电模式按钮进入系统设置","手动开启省电或超级省电"],"不同华为机型和 Android 版本的省电入口可能不同，系统限制时以手动设置为准。"),
("article-27","超级省电按钮的手动跳转与使用边界","省电模式","产品内提供超级省电按钮，点击后尝试进入手机系统省电设置；若系统不允许第三方直接切换，则采用人工点击兜底。",["按钮位于白天模式旁边","点击后进入系统省电相关设置","部分设备可直接跳转，部分设备需手动确认","软件会保留自动执行与人工兜底两种思路"],["点击超级省电按钮","在系统弹窗或设置页确认","手动开启超级省电","重新打开舜王服管检查服务状态"],"超级省电可能限制后台服务和网络，长时间运行站点时应评估保活和通知权限。"),
("article-28","网络状态、联网次数与断网退避确认机制","网络监控","系统会记录断网、联网、网络名称、状态和联网次数，并按退避策略降低频繁检测带来的耗电。",["断网后每分钟确认一次","10 次后改为每 10 分钟确认一次","再 10 次后改为每小时确认一次","联网成功后显示网络详细信息"],["在日志区查看网络状态","断网时观察确认频率变化","恢复网络后查看联网次数","必要时手动触发 DDNS 同步"],"网络名称和详情受安卓系统权限与设备厂商接口影响，部分信息可能需要授权后显示。"),
("article-29","上云服务：七牛云、阿里云 OSS、又拍云配置","上云CDN","上云服务支持多家云存储，配置时应按服务商实际字段填写 Bucket、Endpoint、AccessKey、SecretKey 和云端访问域名。",["七牛云需填写空间、域名和密钥","阿里云 OSS 需填写 Bucket、Endpoint 和密钥","又拍云需填写服务名、操作员和密码等信息","云端目录名作为对象前缀，网站文件按目录结构上传"],["进入上云与 CDN 设置","选择云服务商","按服务商文档填写凭证和域名","保存后测试连接并执行网站级上云"],"AccessKey 和 SecretKey 应使用最小权限子账号，避免使用主账号全权限密钥。"),
("article-30","网站级上云、CDN 目录整理与云端文件删除策略","上云CDN","每个网站可单独开启上云，启用时可选择新文件上传或全部上传；取消勾选时可选择删除云端文件或保留云端文件。",["启用上云后自动整理到 CDN 目录并上传","网站内相关路径按云端域名、对象前缀、目录名和 CDN 路径替换","默认排除 e 目录","取消上云时可删除或保留云端文件","操作过程显示进度条和逐个文件日志"],["在网站编辑页找到上云盒子","勾选启用并点击立即操作","选择新文件上传或全部上传","取消勾选时选择删除云端文件或保留"],["删除云端文件属于外部副作用，执行前应确认云端备份和本地文件均已保留。"]),
]

articles_body = ['<section class="section"><div class="wrap"><div class="section-head"><span class="kicker">ARTICLES</span><h2>资讯文章与使用说明</h2><p>共 %d 篇原创产品说明，覆盖入门、建站、文件、备份、环境、DDNS、网络、待机和上云。</p></div><div class="article-grid">' % len(ARTICLES)]
for slug,title,tag,summary,points,steps,tip in ARTICLES:
    articles_body.append(f'''<a class="article-card" href="{slug}.html"><div class="article-meta">{tag} · {TODAY}</div><h3>{title}</h3><p>{summary}</p><span class="article-more">阅读全文 →</span></a>''')
articles_body.append('</div></div></section>')
articles_body = "".join(articles_body)

# 生成主页面
page("features.html","功能特性_网站管理_文件管理_DDNS_上云CDN_备份恢复 - 功能特性","舜王服管功能覆盖手机与网页双端、网站管理、文件管理、PHP环境、FTP、DDNS、上云CDN、备份恢复、待机日志和网络监控，适合安卓轻量服务器运维。","舜王服管功能,安卓服务器管理,网站管理,文件管理,DDNS,上云CDN,备份恢复",features_body,active="features.html",hero_slides=[
("assets/screenshots/web/web-overview.png","功能特性总览","从手机现场操作到网页精细管理，覆盖网站、文件、环境、备份、DDNS、上云与待机日志等日常运维环节。",'<a class="btn btn-primary" href="download.html">下载 APK</a><a class="btn btn-ghost" href="screenshots.html">查看截图</a>'),
("assets/screenshots/phone/phone-home-day.png","手机端现场运维","服务启停、添加网站、FTP 客户端与服务端、待机日志和网络状态都可以在手机上快速查看。",'<a class="btn btn-primary" href="guide.html">快速开始</a><a class="btn btn-ghost" href="screenshots.html#phone">手机截图</a>'),
("assets/screenshots/web/web-edit-site.png","网页端精细管理","电脑浏览器访问 8000 端口，可完成网站编辑、文件批量处理、备份恢复、环境安装和 phpMyAdmin 管理。",'<a class="btn btn-primary" href="screenshots.html#web">网页截图</a><a class="btn btn-ghost" href="download.html">下载安装</a>')],crumbs=[("网站首页","index.html"),("功能特性","features.html")])
page("screenshots.html","界面截图_手机端_网页端_舜王服管 - 界面截图","查看舜王服管手机端白天夜晚、锁屏待机、FTP、添加网站，以及网页端总览、网站、文件、HTTPS、上云、备份、环境和phpMyAdmin截图。","舜王服管截图,手机端界面,网页端截图,服务器管理界面",screenshots_body,active="screenshots.html",hero_slides=[
("assets/screenshots/web/web-overview.png","手机与网页界面一览","截图来自实际运行界面，覆盖总览、网站、文件、FTP、备份、环境、DDNS 和 phpMyAdmin。",'<a class="btn btn-primary" href="download.html">下载体验</a><a class="btn btn-ghost" href="features.html">功能特性</a>'),
("assets/screenshots/phone/phone-standby.png","手机端待机与实时日志","横屏待机页分区展示设备、IP、CPU、网速、时间、地区和运行日志。",'<a class="btn btn-primary" href="screenshots.html#phone">手机端截图</a><a class="btn btn-ghost" href="guide.html">使用指南</a>'),
("assets/screenshots/web/web-https.png","网页端配置细节","网站编辑页包含 HTTPS 证书、伪静态、404、默认首页、上云开关和文件管理等配置。",'<a class="btn btn-primary" href="screenshots.html#web">网页端截图</a><a class="btn btn-ghost" href="features.html#sites">网站管理</a>')],crumbs=[("网站首页","index.html"),("界面截图","screenshots.html")])
page("download.html","下载安装_舜王服管APK_舜王服务器管理系统手机版 - 下载安装","下载舜王服管 APK，桌面名称舜王服管，支持 Android 8.1 及以上 arm64 设备。页面包含安装步骤、系统要求、首次访问和常见问题。","舜王服管下载,舜王服务器管理系统手机版APK,安卓服务器管理APP下载",download_body,active="download.html",hero_slides=[
("assets/app-icon.png","下载舜王服管 APK","下载地址暂定：http://swms.shunking.cn/shunwangmobileserver.apk，安装后桌面名称为舜王服管。",'<a class="btn btn-primary" href="http://swms.shunking.cn/shunwangmobileserver.apk">立即下载 APK</a><a class="btn btn-ghost" href="guide.html">安装指南</a>'),
("assets/screenshots/web/web-env.png","安装后管理运行环境","环境中心支持 PHP、MariaDB、FTP、phpMyAdmin 等组件的安装、卸载、修复和重启。",'<a class="btn btn-primary" href="features.html#env">环境中心</a><a class="btn btn-ghost" href="guide.html">快速开始</a>'),
("assets/screenshots/phone/phone-ftp-server.png","手机端服务与 FTP","手机端可启动全部服务，也可配置 FTP 客户端和 FTP 服务端，便于局域网文件传输。",'<a class="btn btn-primary" href="screenshots.html#phone">查看手机截图</a><a class="btn btn-ghost" href="download.html">再次下载</a>')],crumbs=[("网站首页","index.html"),("下载安装","download.html")])
page("guide.html","使用指南_首次安装_建站_DDNS_备份_上云 - 使用指南","舜王服管快速开始指南：安装APK、启动服务、访问8000端口、添加网站、管理文件、配置DDNS、备份恢复和开启上云CDN。","舜王服管使用指南,安卓服务器教程,手机建站教程,DDNS配置,上云教程",guide_body,active="guide.html",hero_slides=[
("assets/screenshots/web/web-sites.png","四步完成首次建站","安装 APK、启动服务、访问 8000 端口，再创建网站并上传程序文件。",'<a class="btn btn-primary" href="download.html">下载 APK</a><a class="btn btn-ghost" href="features.html">功能特性</a>'),
("assets/screenshots/web/web-batch-replace.png","文件管理与批量操作","上传、新建、压缩、解压、移动、复制、重命名和批量替换都有明确入口。",'<a class="btn btn-primary" href="screenshots.html#web">查看文件截图</a><a class="btn btn-ghost" href="article-11.html">文件管理说明</a>'),
("assets/screenshots/web/web-backup.png","备份恢复与上云整理","重要站点先备份，再进行批量替换、删除网站或上云整理，恢复过程更稳妥。",'<a class="btn btn-primary" href="article-18.html">备份恢复说明</a><a class="btn btn-ghost" href="article-29.html">上云配置说明</a>')],crumbs=[("网站首页","index.html"),("使用指南","guide.html")])
page("about.html","关于我们_成都舜王科技有限公司互联网事业部 - 关于我们","成都舜王科技有限公司互联网事业部提供舜王服管产品，地址四川省成都市成华区和润路77号，服务热线400-999-0004，备案与版权信息完整公示。","舜王服管,成都舜王科技有限公司,舜王科技互联网事业部,400-999-0004",about_body,active="about.html",hero_slides=[
("assets/app-icon.png","成都舜王科技有限公司互联网事业部","产品名称为舜王服务器管理系统手机版，桌面名称为舜王服管；服务热线 400-999-0004。",'<a class="btn btn-primary" href="tel:4009990004">拨打 400-999-0004</a><a class="btn btn-ghost" href="download.html">下载产品</a>'),
("assets/screenshots/web/web-overview.png","产品实际运行界面","官网截图来自手机端与网页控制端实际界面，功能随版本迭代持续完善。",'<a class="btn btn-primary" href="screenshots.html">查看截图</a><a class="btn btn-ghost" href="features.html">功能特性</a>'),
("assets/screenshots/web/web-phpmyadmin.png","数据库与环境管理","支持 PHP、MariaDB、FTP、phpMyAdmin、DDNS、备份和上云等常用运维能力。",'<a class="btn btn-primary" href="features.html#env">环境中心</a><a class="btn btn-ghost" href="download.html">立即下载</a>')],crumbs=[("网站首页","index.html"),("关于我们","about.html")])
page("articles.html","资讯文章_舜王服管使用教程_安卓服务器运维 - 资讯文章","舜王服管原创使用教程合集，涵盖手机端与网页端协同、建站、文件管理、备份恢复、PHP环境、DDNS、网络待机、超级省电和上云CDN。","舜王服管文章,服务器运维教程,安卓建站,DDNS教程,上云CDN教程",articles_body,active="articles.html",hero_slides=[
("assets/screenshots/web/web-ddns.png","运维实践与使用说明","30 篇原创文章覆盖建站、文件、备份、环境、DDNS、网络、待机和上云。",'<a class="btn btn-primary" href="guide.html">快速开始</a><a class="btn btn-ghost" href="download.html">下载 APK</a>'),
("assets/screenshots/web/web-cloud.png","上云与 CDN 整理","网站级上云支持新文件上传、全部上传、删除云端文件和保留云端文件等确认流程。",'<a class="btn btn-primary" href="article-29.html">上云配置说明</a><a class="btn btn-ghost" href="features.html#cloud">上云功能</a>'),
("assets/screenshots/phone/phone-standby.png","网络、待机与日志","断网退避、联网恢复、DDNS 同步、待机日志和省电入口均有对应说明。",'<a class="btn btn-primary" href="article-21.html">DDNS 说明</a><a class="btn btn-ghost" href="article-25.html">待机日志说明</a>')],crumbs=[("网站首页","index.html"),("资讯文章","articles.html")])

# 生成文章详情
for idx,(slug,title,tag,summary,points,steps,tip) in enumerate(ARTICLES,1):
    desc = summary if 60 <= len(summary) <= 190 else summary + "本文整理舜王服管的实际操作路径、注意事项和常见排查思路，供首次使用和日常维护参考。"
    related = [a for a in ARTICLES if a[0] != slug][:3]
    body = f'''<section class="section"><div class="wrap article-layout">
      <article class="article-content">
        <h2 class="article-title">{title}</h2>
        <div class="article-info">{tag} · {TODAY} · 舜王服管产品说明</div>
        <p>{summary}</p>
        <h2>核心操作要点</h2><ul>{"".join("<li>"+p+"</li>" for p in points)}</ul>
        <h2>建议操作顺序</h2><ol>{"".join("<li>"+p+"</li>" for p in steps)}</ol>
        <h2>适用场景</h2><p>本文适用于舜王服管手机端与网页控制端的日常使用、首次配置和问题排查。不同 Android 版本、设备厂商、云服务商和网络环境可能存在界面差异，实际操作以当前安装版本为准。</p>
        <h2>注意事项</h2><ul><li>{tip}</li><li>涉及删除网站、删除云端文件、清空备份、卸载环境等操作前，应先完成备份并核对目标对象。</li><li>截图或日志分享前，应脱敏密码、密钥、Token、内网地址和服务器敏感信息。</li></ul>
        <h2>小结</h2><p>把手机现场操作、网页端精细管理、定期备份和网络状态检查结合起来，能够减少误操作和故障恢复时间。更多功能可查看 <a href="features.html">功能特性</a>、<a href="guide.html">使用指南</a> 或 <a href="screenshots.html">界面截图</a>。</p>
      </article>
      <aside>
        <div class="side-card"><h3>立即使用</h3><a href="download.html">下载舜王服管 APK</a><a href="guide.html">阅读快速开始</a><a href="screenshots.html">查看界面截图</a></div>
        <div class="side-card"><h3>相关文章</h3>{"".join(f'<a href="{a[0]}.html">{a[1]}</a>' for a in related)}</div>
        <div class="side-card"><h3>全部文章</h3><a href="articles.html">返回资讯文章列表</a></div>
      </aside>
    </div></section>'''
    page(f"{slug}.html", f"{title} - 资讯文章", desc, f"{title},舜王服管,服务器管理教程,{tag}", body,
         active="articles.html", hero_img="assets/screenshots/web/web-overview.png", hero_title=title,
         hero_lead=summary, crumbs=[("网站首页","index.html"),("资讯文章","articles.html"),(title,"")])

# 网站地图
main_pages = [("index.html","网站首页","1.0","daily"),("features.html","功能特性","0.9","weekly"),("screenshots.html","界面截图","0.8","weekly"),("download.html","下载安装","0.9","weekly"),("guide.html","使用指南","0.8","weekly"),("articles.html","资讯文章","0.8","weekly"),("about.html","关于我们","0.6","monthly"),("sitemap.html","网站地图","0.5","monthly")]
sitemap_body = ['<section class="section"><div class="wrap"><div class="section-head"><span class="kicker">SITEMAP</span><h2>网站地图</h2><p>以下入口覆盖产品首页、功能、截图、下载、指南、文章和公司信息。</p></div><div class="sitemap-grid">']
for fname,title,prio,freq in main_pages:
    sitemap_body.append(f'<div class="sitemap-col"><h2>{title}</h2><a href="{fname}">{title}</a></div>')
sitemap_body.append('<div class="sitemap-col"><h2>资讯文章</h2>')
for slug,title,*_ in ARTICLES:
    sitemap_body.append(f'<a href="{slug}.html">{title}</a>')
sitemap_body.append('</div></div></div></section>')
page("sitemap.html","网站地图_全部页面入口 - 网站地图","舜王服管官网网站地图，汇总首页、功能特性、界面截图、下载安装、使用指南、资讯文章、关于我们和30篇产品教程入口，方便用户与搜索引擎快速查找页面。","舜王服管网站地图,产品官网导航", "".join(sitemap_body), active="", hero_slides=[
("assets/app-icon.png","全站页面入口","网站地图汇总首页、功能、截图、下载、指南、文章和关于我们。",'<a class="btn btn-primary" href="index.html">返回网站首页</a><a class="btn btn-ghost" href="features.html">功能特性</a>'),
("assets/screenshots/web/web-overview.png","界面与功能入口","从网站地图可快速进入手机端、网页端截图和下载安装页面。",'<a class="btn btn-primary" href="screenshots.html">界面截图</a><a class="btn btn-ghost" href="download.html">下载安装</a>'),
("assets/screenshots/web/web-ddns.png","30 篇产品教程","文章覆盖建站、文件、备份、环境、DDNS、网络、待机和上云。",'<a class="btn btn-primary" href="articles.html">资讯文章</a><a class="btn btn-ghost" href="guide.html">使用指南</a>')], crumbs=[("网站首页","index.html"),("网站地图","sitemap.html")])

# SEO 四件套
urls = [(f, BASE+f, freq, prio) for f,_,prio,freq in main_pages]
urls += [(slug + ".html", BASE + slug + ".html", "monthly", "0.7") for slug, *_ in ARTICLES]
xml = ['<?xml version="1.0" encoding="UTF-8"?>','<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
for path,loc,freq,prio in urls:
    xml.append(f'  <url><loc>{loc}</loc><lastmod>{TODAY}</lastmod><changefreq>{freq}</changefreq><priority>{prio}</priority></url>')
xml.append('</urlset>')
with open(os.path.join(ROOT,"sitemap.xml"),"w",encoding="utf-8",newline="\n") as f:
    f.write("\n".join(xml))
robots = f'''User-agent: *
Allow: /
Sitemap: {BASE}sitemap.xml

User-agent: GPTBot
Allow: /
User-agent: ClaudeBot
Allow: /
User-agent: PerplexityBot
Allow: /
User-agent: Google-Extended
Allow: /
User-agent: Bytespider
Allow: /
User-agent: Baiduspider
Allow: /
'''
with open(os.path.join(ROOT,"robots.txt"),"w",encoding="utf-8",newline="\n") as f:
    f.write(robots)
llms = f'''# 舜王服管产品官网

舜王服管是舜王服务器管理系统手机版的桌面名称，包名 com.shunwang.htmlrunner，提供安卓手机端与网页控制端协同的轻量服务器管理能力。

## 核心页面
- 网站首页：{BASE}index.html
- 功能特性：{BASE}features.html
- 界面截图：{BASE}screenshots.html
- 下载安装：{BASE}download.html
- 使用指南：{BASE}guide.html
- 资讯文章：{BASE}articles.html
- 关于我们：{BASE}about.html
- 网站地图：{BASE}sitemap.html

## 产品事实
- 下载地址（暂定）：http://swms.shunking.cn/shunwangmobileserver.apk
- 服务热线：400-999-0004
- 地址：四川省成都市成华区和润路77号
- 增值电信业务许可牌照：川B2-20240767
- 蜀ICP备16023211号；川公网安备 51010802000011号；川工商网备 51010820160425082720
- 版权：© 2015-2026 成都舜王科技有限公司互联网事业部 · 版权所有

## 功能范围
手机与网页双端管理、网站编辑、文件管理、FTP、PHP 环境、phpMyAdmin、DDNS、备份恢复、上云 CDN、待机日志、网络状态与省电模式入口。
'''
with open(os.path.join(ROOT,"llms.txt"),"w",encoding="utf-8",newline="\n") as f:
    f.write(llms)

print("generated pages:", len(main_pages) + len(ARTICLES))
print("articles:", len(ARTICLES))
print("sitemap urls:", len(urls))
