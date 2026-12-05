---
title: "FincGAN: A Gan Framework of Imbalanced Node Classification on Heterogeneous Graph Neural Network"
collection: publications
category: conferences
permalink: /publication/fincgan
# excerpt: 'This paper is about fixing template issue #693.'
date: 2024-02-17
venue: 'In Proceedings of IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)'
authors: 'Hung-Chun Hsu*, Ting-Le Lin*, Bo-Jun Wu, Ming-Yi Hong, Che Lin, Chih-Yu Wang'
image: 'pub-fincgan-poster.webp'
image_video: 'pub-fincgan.mp4'
image_width: 1280
image_height: 720
paperurl: 'https://ieeexplore.ieee.org/document/10448064'
# citation: 'Your Name, You. (2024). &quot;Paper Title Number 3.&quot; <i>GitHub Journal of Bugs</i>. 1(3).'
featured: true
---

<!-- Image for individual page -->
<div style="text-align: center; margin-bottom: 20px;">
  {% include paper-figure.html image=page.image video=page.image_video width=page.image_width height=page.image_height alt="FincGAN Framework Illustration" style="width: 70%; height: auto; margin-bottom: 15px; border-radius: 5px;" %}
</div>

<h2 style="text-align: left;">TL;DR</h2>

<div style="text-align: left; margin-bottom: 20px;">
  <p>FincGAN is a node generation framework designed to address the issue of node class imbalance, aiming to prevent Graph Neural Network (GNN) models trained on such imbalanced graph data from exhibiting a bias toward predicting the majority class in node classification tasks.</p>
  
  <p>FincGAN leverages a Generative Adversarial Network (GAN) to produce synthetic nodes, which are then integrated into the original graph to alleviate the class imbalance. However, generating synthetic nodes that closely resemble real nodes remains a challenging problem. For further details, please refer to our paper!</p>
</div>