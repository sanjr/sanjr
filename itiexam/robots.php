<?php
/* Served at /robots.txt */
require __DIR__ . '/includes/config.php';
header('Content-Type: text/plain; charset=utf-8');
header('Cache-Control: public, max-age=600');          // the CDN refreshes it within 10 minutes after a change
// Content-Signal (contentsignals.org): search engines may index, AI assistants may use pages to answer a question
// (with a link back), but the content may not be used to train AI models.
echo "# Content signals: search=yes (search engines may index), ai-input=yes (AI answers may use and link pages),\n"
    . "# ai-train=no (do not use this content to train or fine-tune AI models).\n"
    . "User-agent: *\nContent-Signal: search=yes, ai-input=yes, ai-train=no\nAllow: /\nDisallow: /search/\nDisallow: /admin/\n\n"
    . "# For AI agents: " . SITE_URL . "/llms.txt\n"
    . "Sitemap: " . SITE_URL . "/sitemap.xml\n";
