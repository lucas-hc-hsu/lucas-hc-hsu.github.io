---
permalink: /
title: "Lucas Here! 👋"
seo_title: "Hung-Chun Hsu"
description: "Hung-Chun Hsu (Lucas Hsu, Hung Chun Hsu, 許鴻君), also known as Lucas (Hung-Chun) Hsu."
keywords: "Hung-Chun Hsu, Hung Chun Hsu, Lucas Hsu, Lucas (Hung-Chun) Hsu, 許鴻君"
author_profile: true
redirect_from: 
  - /about/
  - /about.html
---

Hi, I'm Hung-Chun, a Research Assistant at the CFDA Lab, Academia Sinica, Taiwan.

<div class="research-focus" markdown="0">
<div class="research-focus__title">Research focus</div>
<div class="research-focus__animations">
{% include research-focus-animation.html name="conversation" scheme="light" alt="Conversational AI: conversations across humans, between humans and LLMs, and across LLMs" %}
{% include research-focus-animation.html name="conversation" scheme="dark" alt="Conversational AI: conversations across humans, between humans and LLMs, and across LLMs" %}
{% include research-focus-animation.html name="retrieval" scheme="light" alt="Information retrieval: a retriever finds the top-k passages in a corpus, and the LLM answers with citations" %}
{% include research-focus-animation.html name="retrieval" scheme="dark" alt="Information retrieval: a retriever finds the top-k passages in a corpus, and the LLM answers with citations" %}
{% include research-focus-animation.html name="text-and-images" scheme="light" alt="Multimodal LLMs: image patches and words in one token sequence, answered with text and an image" %}
{% include research-focus-animation.html name="text-and-images" scheme="dark" alt="Multimodal LLMs: image patches and words in one token sequence, answered with text and an image" %}
</div>
{% include research-focus-icons.html %}
<p class="research-focus__sentence">I build language models that hold a conversation, answer from retrieved evidence, and understand text and images together.</p>
</div>
<script src="{{ '/assets/js/research-focus.js' | relative_url }}" defer></script>

{% include phd-callout.html %}

## Recent Research

{% include base_path %}

<style>
/* Recent Research 的卡片連結與內文同色，只靠底線表示可點擊 */
.research-card a,
.research-card a:visited,
.research-card a:hover,
.research-card a:focus {
  color: var(--global-text-color);
}
</style>

{% comment %} Homepage selection is controlled by `featured: true` in each _publications file, not by date. {% endcomment %}
{% assign recent_publications = site.publications | where_exp: "post", "post.featured" | sort: 'date' | reverse %}

{% for post in recent_publications %}
<div class="research-card" style="display: flex; align-items: stretch; gap: 15px; margin: 15px 0; flex-wrap: wrap;">
  <div style="flex: 0 0 320px; max-width: 100%; min-width: 150px; display: flex; align-items: center; justify-content: center; background-color: #fff; border-radius: 5px; overflow: hidden;">
    {% if post.image %}
      {% if forloop.index > 1 %}{% assign figure_lazy = true %}{% else %}{% assign figure_lazy = false %}{% endif %}
      {% include paper-figure.html image=post.image video=post.image_video width=post.image_width height=post.image_height alt=post.title lazy=figure_lazy style="width: 100%; height: auto; max-height: 100%; object-fit: contain; display: block;" %}
    {% endif %}
  </div>
  <div style="flex: 1; min-width: 250px;">
    <p style="margin-top: 0; margin-bottom: 5px; font-weight: 550;">
      <a href="{{ post.url }}">{{ post.title }}</a>
    </p>
    {% if post.authors %}
      {% assign authors_with_underline = post.authors | replace: "Hung Chun Hsu", "<u>Hung Chun Hsu</u>" | replace: "Hung-Chun Hsu", "<u>Hung-Chun Hsu</u>" %}
      <p style="font-size: 0.85em; margin-bottom: 3px;">{{ authors_with_underline }}</p>
    {% endif %}
    <p style="font-size: 0.85em; margin-bottom: 0;">
      {% if post.paperurl %}<a href="{{ post.paperurl }}" target="_blank" rel="noopener noreferrer"><i>{{ post.venue }}</i>, {{ post.date | default: "1900-01-01" | date: "%Y" }}</a>
      {% else %}<i>{{ post.venue }}</i>, {{ post.date | default: "1900-01-01" | date: "%Y" }}{% endif %}
    </p>
    {% include publication-buttons.html post=post %}
  </div>
</div>
{% endfor %}

<div style="margin-top: 15px; text-align: center;">
  <a href="/publications/" class="btn btn--inverse">
    <i class="fas fa-external-link-alt"></i> View all publications
  </a>
</div>

## News

<style>
.news-section ul {
  margin: 0;
  padding-left: 0;
  list-style: none;
}
.news-section ul li {
  display: grid;
  grid-template-columns: 5em 1fr;
  column-gap: 0.75em;
  margin: 0;
  padding: 0.4em 0;
  font-size: 0.9em;
  line-height: 1.45;
}
.news-section .news-date {
  color: var(--global-text-color-medium);
  font-variant-numeric: tabular-nums;
  white-space: nowrap;
}
@media (max-width: 600px) {
  .news-section ul li {
    display: block;
    padding: 0.4em 0;
  }
  .news-section .news-date {
    display: block;
  }
}
</style>

<script>
document.addEventListener('DOMContentLoaded', function() {
  /* Open external news links in a new tab; links to this site stay in place.
     A block comment: compress_html puts the page on one line in production. */
  var newsLinks = document.querySelectorAll('.news-section a');
  newsLinks.forEach(function(link) {
    if (link.hostname && link.hostname !== window.location.hostname) {
      link.setAttribute('target', '_blank');
      link.setAttribute('rel', 'noopener noreferrer');
    }
  });
});
</script>

<div class="news-section" markdown="1">

- <span class="news-date">Nov 2026</span><span>In the TREC 2026 User Simulation Track, our user simulators came 1st of 8 teams in matching the human-likeness of real users. Our best run scored 2.83 out of 4, nearly identical to the 2.85 of real users. We also placed 3rd of 8 teams in matching the dialogue acts of real users. [See the results](/memorable-moments/#trec-usersim-2026)</span>
- <span class="news-date">May 2026</span><span>I presented [VLM: From Late Fusion to Early Fusion](/talks/) at the CFDA, CLIP &amp; LKT Labs Joint Laboratory Seminar.</span>
- <span class="news-date">Apr 2026</span><span>I presented [Dive into Qwen3.5 Key Techniques](/talks/) across three sessions of the CFDA, CLIP &amp; LKT Labs Joint Laboratory Seminar.</span>
- <span class="news-date">Dec 2025</span><span>Our team achieved strong results in TREC iKAT 2025: 1st in Offline Generated Response (generation-only), 4th in Online Interactive Response Generation, and 5th in Offline Passage Ranking! [See the rankings](/memorable-moments/#trec-ikat-2025)</span>
- <span class="news-date">Apr 2024</span><span>I was fortunate to join the CFDA Lab at Academia Sinica, Taiwan, as a research assistant, working with Prof. Chuan-Ju Wang and Prof. Ming-Feng Tsai.</span>
- <span class="news-date">Aug 2023</span><span>I graduated top of my class from the National Taiwan University Data Science M.S. program, with a thesis on imbalanced node classification in heterogeneous graph neural networks! I was fortunate to work with Prof. Chiu-Yu Wang at Academia Sinica and Prof. Che Lin at NTU.</span>

</div>
