<?php
/* Served at /llms.txt – a short Markdown guide to the website for AI assistants (llmstxt.org). Built from the live content. */
define('NO_SESSION', true);
require __DIR__ . '/includes/functions.php';
require_once __DIR__ . '/includes/notes.php';
header('Content-Type: text/plain; charset=utf-8');
header('Cache-Control: public, max-age=3600');
header('X-Robots-Tag: noindex');

$u = fn(string $p) => SITE_URL . $p;
$one = fn(string $s) => trim(preg_replace('/\s+/', ' ', strip_tags($s)));
$out = '# ' . SITE_NAME . "\n\n"
    . '> ' . ($one(setting('site_description')) ?: 'Free ITI exam preparation for all NCVT trades: CBT mock tests, previous year question papers, theory notes, syllabus PDFs, ITI jobs and apprenticeship updates.') . "\n\n"
    . "ITIExam.com is a free website for students of Indian ITIs (Industrial Training Institutes) preparing for the NCVT / SCVT CBT exams. "
    . "Content is in simple English; theory notes can be read in Hindi, Marathi and other Indian languages. Everything is free; no login is needed to read.\n\n"
    . "Every page is also available as Markdown: request it with the header `Accept: text/markdown` or add `?format=md` to the address. "
    . "AI agents can also use the MCP server at " . $u('/mcp') . " (card: " . $u('/.well-known/mcp/server-card.json') . ").\n\n";

$out .= "## Main pages\n\n"
    . "- [Home](" . $u('/') . "): overview, latest mock tests, jobs and exam updates\n"
    . "- [All ITI trades](" . $u('/trades/') . "): every trade with its mock tests, notes and syllabus\n"
    . "- [ITI mock tests](" . $u('/mock-test/') . "): free online CBT practice tests\n"
    . "- [Previous year papers](" . $u('/previous-papers/') . "): ITI question papers with answers\n"
    . "- [Study material](" . $u('/study-material/') . "): theory notes and PDFs\n"
    . "- [ITI syllabus](" . $u('/syllabus/') . "): official DGT / NCVT syllabus PDFs for every trade\n"
    . "- [ITI jobs](" . $u('/jobs/') . "): government, private and apprenticeship openings for ITI pass students\n"
    . "- [Search](" . $u('/search/?q=fitter') . "): search trades, tests, syllabus, jobs and articles (change q=)\n\n";

$trades = db()->query("SELECT * FROM trades WHERE status = 'published' ORDER BY kind DESC, sort_order, name")->fetchAll();
$out .= "## ITI trades and subjects\n\n";
foreach ($trades as $t) {
    $extra = notes_count((int)$t['id']) ? ' · [Theory notes](' . $u(notes_url($t)) . ')' : '';
    $out .= '- [' . $t['name'] . '](' . $u(trade_url($t)) . ')' . ($t['full_name'] && $t['full_name'] !== $t['name'] ? ' – ' . $one($t['full_name']) : '')
        . ($t['duration'] ? ' (' . $t['duration'] . ')' : '') . $extra . "\n";
}

$jobs = latest_jobs(10);
if ($jobs) {
    $out .= "\n## Latest ITI jobs\n\n";
    foreach ($jobs as $j) $out .= '- [' . $one($j['title']) . '](' . $u(job_url($j)) . ')' . ($j['last_date'] ? ' – last date ' . nice_date($j['last_date']) : '') . "\n";
}

$pages = db()->query("SELECT slug, title FROM pages WHERE status = 'published' AND category IN ('article', 'exam-update') ORDER BY created_at DESC LIMIT 15")->fetchAll();
if ($pages) {
    $out .= "\n## Articles and exam updates\n\n";
    foreach ($pages as $p) $out .= '- [' . $one($p['title']) . '](' . $u('/' . $p['slug'] . '/') . ")\n";
}

$out .= "\n## Optional\n\n"
    . "- [About](" . $u('/about/') . ")\n"
    . "- [Contact](" . $u('/contact/') . "): " . contact_email() . "\n"
    . "- [Sitemap](" . $u('/sitemap.xml') . ")\n";
echo $out;
