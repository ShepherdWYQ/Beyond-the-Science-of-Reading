---
layout: default
title: 超越阅读科学 · 让读写教学与学习科学相结合
permalink: /
home: true
---

<section class="hero">
  <div>
    <div class="eyebrow">教育学　 /　 简体中文校订版 · 修订号 1.1</div>
    <h1>超越阅读科学</h1>
    <p class="sub">让读写教学与学习科学相结合</p>
    <p class="by">娜塔莉·韦克斯勒　<span lang="en">Natalie Wexler</span></p>
    <p class="lede">孩子能把一段话里的每个字都读出来，为什么还是读不懂？从一间间真实的教室出发，看看背景知识、记忆与写作怎样改变孩子的阅读。</p>
    <div class="actions"><a class="start" href="{{ '/chapters/Introduction.html' | relative_url }}">从引言读起　→</a><a href="{{ '/SUMMARY.html' | relative_url }}">浏览全书目录</a></div>
    <p class="edition"><a href="{{ '/downloads/beyond-reading-science-zh-CN.pdf' | relative_url }}" download>下载校订版 PDF ↓</a>　·　<a href="{{ '/progress.html' | relative_url }}">版本说明与版权反馈</a></p>
  </div>
  <div class="bookplate" aria-hidden="true"><div class="jacket">
    <small> NATALIE WEXLER</small><b>Beyond the<br>Science of<br>Reading</b>
    <img alt="" src="{{ '/assets/leaves.svg' | relative_url }}">
    <small>CONNECTING LITERACY INSTRUCTION<br>TO THE SCIENCE OF LEARNING</small>
  </div></div>
</section>

<section class="shelf">
  <h2>九章正文</h2>
  <div class="listing">
  {% assign main_chapters = site.pages | where: "mode", "chapter" | sort: "order" %}
  {% for ch in main_chapters %}
    <a href="{{ ch.url | relative_url }}"><small>{{ ch.number }}</small><span>{{ ch.title | escape }}</span><i>↗</i></a>
  {% endfor %}
  </div>
</section>
