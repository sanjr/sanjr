<?php
/* Help for AI agents and link previews:
   - every page as Markdown (Accept: text/markdown or ?format=md) with an RFC 8288 Link header pointing to it and to /llms.txt
   - a 1200×630 share picture (Open Graph image) made for each page from its title: /og/<key>.jpg (og.php) */

/** The visitor (an AI agent) asked for Markdown instead of HTML? */
function agent_wants_markdown(): bool
{
    if (($_GET['format'] ?? '') === 'md') return true;
    $acc = strtolower((string)($_SERVER['HTTP_ACCEPT'] ?? ''));
    if (!str_contains($acc, 'text/markdown') && !str_contains($acc, 'text/x-markdown')) return false;
    $q = ['md' => 0.0, 'html' => 0.0];
    foreach (explode(',', $acc) as $part) {
        $bits = array_map('trim', explode(';', $part));
        $w = 1.0;
        foreach (array_slice($bits, 1) as $b) if (str_starts_with($b, 'q=')) $w = (float)substr($b, 2);
        if (in_array($bits[0], ['text/markdown', 'text/x-markdown'], true)) $q['md'] = max($q['md'], $w);
        if (in_array($bits[0], ['text/html', 'application/xhtml+xml'], true)) $q['html'] = max($q['html'], $w);
    }
    return $q['md'] > 0 && $q['md'] >= $q['html'];
}

/** Called by header.php before any output: Link header for agents, and the Markdown version when it is asked for. */
function agent_page_start(string $title, string $desc, string $canonical): void
{
    if (headers_sent()) return;
    $md = $canonical . (str_contains($canonical, '?') ? '&' : '?') . 'format=md';
    header('Link: <' . SITE_URL . '/llms.txt>; rel="describedby"; type="text/plain"; title="llms.txt", <' . $md . '>; rel="alternate"; type="text/markdown", <'
        . SITE_URL . '/.well-known/mcp/server-card.json>; rel="service-desc"; type="application/json"', false);
    header('Vary: Accept', false);
    if (!agent_wants_markdown()) return;
    header('Content-Type: text/markdown; charset=utf-8');
    header('X-Robots-Tag: noindex');                       // Google keeps the HTML page; the Markdown copy is for agents
    header('Link: <' . $canonical . '>; rel="canonical"', false);
    ob_start(fn(string $html, int $phase) => ($phase & PHP_OUTPUT_HANDLER_FINAL) ? agent_markdown($html, $title, $desc, $canonical) : '', 0);
}

/** The page's main content as Markdown (front matter with title, description and address first). */
function agent_markdown(string $html, string $title, string $desc, string $url): string
{
    $doc = new DOMDocument();
    libxml_use_internal_errors(true);
    $doc->loadHTML('<?xml encoding="UTF-8">' . $html, LIBXML_NONET | LIBXML_COMPACT);
    libxml_clear_errors();
    $main = $doc->getElementsByTagName('main')->item(0) ?? $doc->getElementsByTagName('body')->item(0);
    $body = $main ? md_node($main) : '';
    $body = preg_replace("/[ \t]+\n/", "\n", $body);
    $body = trim(preg_replace("/\n{3,}/", "\n\n", $body));
    $q = fn(string $s) => '"' . str_replace(['\\', '"'], ['\\\\', '\"'], $s) . '"';
    return "---\ntitle: " . $q($title) . "\ndescription: " . $q($desc) . "\nurl: " . $url . "\nsite: " . SITE_NAME . "\n---\n\n" . $body . "\n";
}

function md_node(DOMNode $n, int $depth = 0): string
{
    if ($n instanceof DOMText) return preg_replace('/\s+/u', ' ', $n->nodeValue);
    if (!$n instanceof DOMElement) return '';
    $tag = strtolower($n->tagName);
    if (in_array($tag, ['script', 'style', 'svg', 'noscript', 'form', 'button', 'input', 'select', 'textarea', 'iframe', 'template', 'nav', 'dialog', 'canvas', 'video', 'audio', 'ins'], true)) return '';
    if ($n->hasAttribute('hidden') || $n->getAttribute('aria-hidden') === 'true') return '';
    if (preg_match('/\b(ad-box|itx-ad|sr-only|skip-link|hero-fx)\b/', $n->getAttribute('class'))) return '';
    $kids = function () use ($n, $depth) { $s = ''; foreach ($n->childNodes as $c) $s .= md_node($c, $depth); return $s; };
    $abs = fn(string $u) => preg_match('~^(https?:|mailto:|tel:)~i', $u) ? $u : (str_starts_with($u, '/') ? SITE_URL . $u : $u);
    switch ($tag) {
        case 'h1': case 'h2': case 'h3': case 'h4': case 'h5': case 'h6':
            $t = trim(preg_replace('/\s+/u', ' ', $kids()));
            return $t === '' ? '' : "\n\n" . str_repeat('#', (int)$tag[1]) . ' ' . $t . "\n\n";
        case 'p': case 'figcaption': return "\n\n" . trim($kids()) . "\n\n";
        case 'br': return "  \n";
        case 'hr': return "\n\n---\n\n";
        case 'strong': case 'b': $t = trim($kids()); return $t === '' ? '' : ' **' . $t . '** ';
        case 'em': case 'i': $t = trim($kids()); return $t === '' ? '' : ' *' . $t . '* ';
        case 'code': return '`' . trim($n->textContent) . '`';
        case 'pre': return "\n\n```\n" . rtrim($n->textContent) . "\n```\n\n";
        case 'blockquote': return "\n\n> " . str_replace("\n", "\n> ", trim($kids())) . "\n\n";
        case 'img':
            $alt = trim($n->getAttribute('alt'));
            return $alt === '' ? '' : '![' . $alt . '](' . $abs($n->getAttribute('src')) . ')';
        case 'a':
            $t = trim(preg_replace('/\s+/u', ' ', $kids()));
            $h = trim($n->getAttribute('href'));
            $t = trim(preg_replace('/(^|\s)#{1,6}\s+/', '$1', $t));               // a card link holding a heading
            if ($t === '') return '';
            if ($h === '' || $h[0] === '#' || stripos($h, 'javascript:') === 0) return ' ' . $t . ' ';
            $block = false;                                                        // card links get a line of their own
            foreach ($n->childNodes as $c) if ($c instanceof DOMElement && preg_match('/^(h[1-6]|p|div|ul|ol)$/i', $c->tagName)) $block = true;
            return $block ? "\n- [" . $t . '](' . $abs($h) . ")\n" : ' [' . $t . '](' . $abs($h) . ') ';
        case 'ul': case 'ol':
            $out = "\n"; $i = 0;
            foreach ($n->childNodes as $li) {
                if (!$li instanceof DOMElement || strtolower($li->tagName) !== 'li') continue;
                $t = '';
                foreach ($li->childNodes as $c) $t .= md_node($c, $depth + 1);
                $t = trim(preg_replace("/\n{2,}/", "\n", preg_replace('/[ \t]+/', ' ', $t)));
                if ($t === '') continue;
                $out .= str_repeat('  ', $depth) . ($tag === 'ol' ? (++$i) . '. ' : '- ') . str_replace("\n", "\n" . str_repeat('  ', $depth + 1), $t) . "\n";
            }
            return $out . "\n";
        case 'table':
            $rows = [];
            foreach ($n->getElementsByTagName('tr') as $tr) {
                $cells = [];
                foreach ($tr->childNodes as $td) if ($td instanceof DOMElement && in_array(strtolower($td->tagName), ['td', 'th'], true))
                    $cells[] = str_replace('|', '\|', trim(preg_replace('/\s+/u', ' ', md_node($td))));
                if ($cells) $rows[] = '| ' . implode(' | ', $cells) . ' |';
            }
            if (!$rows) return '';
            array_splice($rows, 1, 0, '|' . str_repeat(' --- |', substr_count($rows[0], ' | ') + 1));
            return "\n\n" . implode("\n", $rows) . "\n\n";
        case 'summary': return "\n\n**" . trim($kids()) . "**\n\n";
        case 'div': case 'section': case 'article': case 'header': case 'footer': case 'aside': case 'details': case 'figure': case 'li': case 'dl': case 'dd': case 'dt':
            return "\n" . $kids() . "\n";
    }
    return $kids();
}

/* ---------- Share picture (Open Graph image) for each page ---------- */
const OG_CARD_VER = 2;
function og_dir(): string { return dirname(__DIR__) . '/data/og'; }

/** Kind of page, shown on the picture as a small label. */
function og_kind_label(): string
{
    return match (ad_page_type()) {
        'trade' => 'ITI TRADE', 'notes' => 'THEORY NOTES', 'cbt' => 'CBT MOCK TEST', 'jobs' => 'ITI JOBS', 'syllabus' => 'ITI SYLLABUS',
        default => 'ITI EXAM',
    };
}

/** Address of this page's share picture, or '' when the server cannot draw text (GD + FreeType missing). */
function og_card_url(array $meta, string $title): string
{
    if (!function_exists('imagettftext') || !function_exists('imagejpeg')) return '';
    $t = trim(preg_replace('/\s*\|\s*(ITI ?Exam(\.com)?|' . preg_quote(SITE_NAME, '/') . ')\s*$/i', '', $title));
    $sub = '';
    if (!empty($meta['og_title'])) $t = $meta['og_title'];
    elseif (preg_match('/^(.{12,}?)\s+[–—]\s+(.+)$/u', $t, $m)) [$t, $sub] = [$m[1], $m[2]];
    $spec = ['v' => OG_CARD_VER, 'title' => mb_substr($t, 0, 140), 'sub' => mb_substr($meta['og_sub'] ?? $sub, 0, 160), 'kind' => $meta['og_kind'] ?? og_kind_label()];
    $json = json_encode($spec, JSON_UNESCAPED_UNICODE);
    $key = substr(sha1($json), 0, 16);
    $f = og_dir() . "/$key.json";
    if (!is_file($f)) {
        if (!is_dir(og_dir()) && !@mkdir(og_dir(), 0755, true)) return '';
        if (@file_put_contents($f, $json, LOCK_EX) === false) return '';
    }
    return SITE_URL . "/og/$key.jpg";
}

/** Draw the 1200×630 picture for one saved card (see og_card_url). */
function og_card_render(array $s): GdImage
{
    $W = 1200; $H = 630;
    $im = imagecreatetruecolor($W, $H);
    imagealphablending($im, true);
    imageantialias($im, true);
    $bold = dirname(__DIR__) . '/assets/fonts/Poppins-Bold.ttf';
    $med = dirname(__DIR__) . '/assets/fonts/Poppins-Medium.ttf';
    // background: deep blue diagonal gradient
    for ($y = 0; $y < $H; $y++) {
        $k = $y / $H;
        imageline($im, 0, $y, $W, $y, imagecolorallocate($im, (int)(11 + 10 * $k), (int)(42 + 28 * $k), (int)(111 + 90 * $k)));
    }
    $soft = imagecolorallocatealpha($im, 255, 255, 255, 118);
    imagefilledellipse($im, 1080, 80, 520, 520, $soft);
    imagefilledellipse($im, 980, 560, 360, 360, $soft);
    $white = imagecolorallocate($im, 255, 255, 255);
    $muted = imagecolorallocate($im, 200, 218, 255);
    $orange = imagecolorallocate($im, 255, 153, 0);
    $navy = imagecolorallocate($im, 11, 42, 111);
    // logo on a white rounded tile (right)
    $tile = function (int $x, int $y, int $w, int $h, int $r, int $c) use ($im) {
        imagefilledrectangle($im, $x + $r, $y, $x + $w - $r, $y + $h, $c);
        imagefilledrectangle($im, $x, $y + $r, $x + $w, $y + $h - $r, $c);
        foreach ([[$x + $r, $y + $r], [$x + $w - $r, $y + $r], [$x + $r, $y + $h - $r], [$x + $w - $r, $y + $h - $r]] as [$cx, $cy]) imagefilledellipse($im, $cx, $cy, $r * 2, $r * 2, $c);
    };
    $tile(860, 150, 280, 280, 36, $white);
    if (is_file($lp = dirname(__DIR__) . '/assets/img/logo.png') && ($logo = @imagecreatefrompng($lp))) {
        imagecopyresampled($im, $logo, 875, 165, 0, 0, 250, 250, imagesx($logo), imagesy($logo));
    }
    // brand line
    imagettftext($im, 30, 0, 64, 92, $white, $bold, 'ITIExam.com');
    imagettftext($im, 17, 0, 66, 126, $muted, $med, 'Learn • Test • Get Jobs');
    // kind label
    $kind = strtoupper($s['kind'] ?: 'ITI EXAM');
    $bb = imagettfbbox(15, 0, $bold, $kind);
    $kw = $bb[2] - $bb[0] + 36;
    $tile(64, 168, $kw, 40, 20, $orange);
    imagettftext($im, 15, 0, 82, 196, $navy, $bold, $kind);
    // title: largest size that fits in 3 lines
    $wrap = function (string $text, string $font, float $size, int $maxW): array {
        $lines = []; $cur = '';
        foreach (preg_split('/\s+/u', trim($text)) as $w) {
            $try = $cur === '' ? $w : "$cur $w";
            $b = imagettfbbox($size, 0, $font, $try);
            if ($b[2] - $b[0] > $maxW && $cur !== '') { $lines[] = $cur; $cur = $w; } else $cur = $try;
        }
        if ($cur !== '') $lines[] = $cur;
        return $lines;
    };
    $maxW = 760;
    // two lines at a big size if possible, else up to three smaller lines
    for ($size = 58; $size >= 42; $size -= 2) { $lines = $wrap($s['title'], $bold, $size, $maxW); if (count($lines) <= 2) break; }
    if (count($lines) > 2) for ($size = 46; $size >= 30; $size -= 2) { $lines = $wrap($s['title'], $bold, $size, $maxW); if (count($lines) <= 3) break; }
    if (count($lines) > 3) { $lines = array_slice($lines, 0, 3); $lines[2] = rtrim($lines[2], ' ,.;:–-') . '…'; }
    $y = 250 + (int)($size * 1.0);
    foreach ($lines as $ln) { imagettftext($im, $size, 0, 64, $y, $white, $bold, $ln); $y += (int)($size * 1.38); }
    // subtitle: up to 2 lines
    if ($s['sub'] !== '') {
        $sl = $wrap($s['sub'], $med, 22, $maxW);
        if (count($sl) > 2) { $sl = array_slice($sl, 0, 2); $sl[1] = rtrim($sl[1], ' ,.;:–-') . '…'; }
        $y += 4;
        foreach ($sl as $ln) { if ($y > $H - 96) break; imagettftext($im, 22, 0, 66, $y, $muted, $med, $ln); $y += 36; }
    }
    // footer band
    imagefilledrectangle($im, 0, $H - 72, $W, $H, imagecolorallocate($im, 7, 27, 74));
    imagefilledrectangle($im, 0, $H - 72, $W, $H - 68, $orange);
    imagettftext($im, 18, 0, 64, $H - 27, $muted, $med, 'Free Mock Tests • Theory Notes • Syllabus • Question Papers • Jobs');
    $bb = imagettfbbox(22, 0, $bold, 'itiexam.com');
    imagettftext($im, 22, 0, $W - 64 - ($bb[2] - $bb[0]), $H - 25, $orange, $bold, 'itiexam.com');
    return $im;
}
