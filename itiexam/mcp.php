<?php
/* MCP server for AI agents (Model Context Protocol, Streamable HTTP transport, JSON responses).
   POST /mcp                               JSON-RPC: initialize, tools/list, tools/call, ping
   GET  /.well-known/mcp/server-card.json  MCP Server Card (SEP-1649), also /.well-known/mcp.json
   Read-only: every tool only reads published content that is already public on the website. */
define('NO_SESSION', true);
require __DIR__ . '/includes/functions.php';
require_once __DIR__ . '/includes/search-lib.php';
require_once __DIR__ . '/includes/notes.php';

const MCP_VERSION = '1.0.0';
const MCP_PROTOCOLS = ['2025-11-25', '2025-06-18', '2025-03-26', '2024-11-05'];

header('Access-Control-Allow-Origin: *');
header('Access-Control-Allow-Methods: GET, POST, OPTIONS');
header('Access-Control-Allow-Headers: Content-Type, Accept, Mcp-Session-Id, Mcp-Protocol-Version, Last-Event-ID');
header('Access-Control-Expose-Headers: Mcp-Session-Id, Mcp-Protocol-Version');
header('Cache-Control: no-store');
header('X-Robots-Tag: noindex');

/** The tools this server offers (also listed in the server card and registered for in-browser agents by main.js). */
function mcp_tools(): array
{
    $ro = ['readOnlyHint' => true, 'destructiveHint' => false, 'idempotentHint' => true, 'openWorldHint' => false];
    return [
        ['name' => 'search_site', 'title' => 'Search ITI Exam',
         'description' => 'Search ITIExam.com for ITI trades, CBT mock tests, syllabus PDFs, ITI jobs and articles. Returns titles with links.',
         'inputSchema' => ['type' => 'object', 'properties' => ['query' => ['type' => 'string', 'description' => 'What to look for, e.g. "fitter mock test", "COPA syllabus", "electrician jobs"'],
             'limit' => ['type' => 'integer', 'minimum' => 1, 'maximum' => 20, 'default' => 8, 'description' => 'Most results per group']], 'required' => ['query']],
         'annotations' => $ro],
        ['name' => 'list_trades', 'title' => 'List ITI trades',
         'description' => 'All ITI (NCVT) trades and common subjects on ITIExam.com with duration, sector and page link.',
         'inputSchema' => ['type' => 'object', 'properties' => new stdClass()], 'annotations' => $ro],
        ['name' => 'get_trade', 'title' => 'ITI trade details',
         'description' => 'Details of one ITI trade: overview, duration, NSQF level, exam pattern, and links to its mock tests, previous papers, theory notes, syllabus and study material.',
         'inputSchema' => ['type' => 'object', 'properties' => ['trade' => ['type' => 'string', 'description' => 'Trade name or slug, e.g. "fitter", "electrician", "copa"']], 'required' => ['trade']],
         'annotations' => $ro],
        ['name' => 'latest_jobs', 'title' => 'Latest ITI jobs',
         'description' => 'Current ITI job openings and apprenticeships (not yet closed) with company, location, last date and link.',
         'inputSchema' => ['type' => 'object', 'properties' => ['trade' => ['type' => 'string', 'description' => 'Only jobs for this trade (optional), e.g. "Fitter"'],
             'limit' => ['type' => 'integer', 'minimum' => 1, 'maximum' => 30, 'default' => 10]]],
         'annotations' => $ro],
    ];
}

function mcp_card(): array
{
    $endpoint = SITE_URL . '/mcp';
    return [
        '$schema' => 'https://static.modelcontextprotocol.io/schemas/mcp-server-card/v1.json',
        'version' => '1.0',
        'protocolVersion' => MCP_PROTOCOLS[1],
        'name' => 'ITI Exam',
        'serverInfo' => ['name' => 'com.itiexam/mcp', 'title' => 'ITI Exam (ITIExam.com)', 'version' => MCP_VERSION],
        'description' => 'Free ITI exam preparation for all NCVT trades: search trades, CBT mock tests, theory notes, syllabus and ITI jobs.',
        'iconUrl' => SITE_URL . '/assets/img/icon-192.png',
        'websiteUrl' => SITE_URL . '/',
        'documentationUrl' => SITE_URL . '/llms.txt',
        'endpoint' => $endpoint,
        'transport' => ['type' => 'streamable-http', 'endpoint' => $endpoint],
        'remotes' => [['type' => 'streamable-http', 'url' => $endpoint]],
        'capabilities' => ['tools' => ['listChanged' => false]],
        'authentication' => ['required' => false, 'schemes' => []],
        'tools' => array_map(fn($t) => ['name' => $t['name'], 'title' => $t['title'], 'description' => $t['description'], 'inputSchema' => $t['inputSchema']], mcp_tools()),
    ];
}

function mcp_json($data, int $code = 200): never
{
    http_response_code($code);
    header('Content-Type: application/json; charset=utf-8');
    echo json_encode($data, JSON_UNESCAPED_SLASHES | JSON_UNESCAPED_UNICODE | JSON_PRETTY_PRINT);
    exit;
}

$abs = fn(string $u) => $u === '' || preg_match('~^https?://~i', $u) ? $u : SITE_URL . $u;

/** Run one tool. Returns plain data (sent as JSON text + structuredContent). */
function mcp_call(string $name, array $a, callable $abs): array
{
    switch ($name) {
        case 'search_site':
            $q = trim(mb_substr((string)($a['query'] ?? ''), 0, 80));
            if (mb_strlen($q) < 2) throw new InvalidArgumentException('query must have at least 2 characters');
            [$res] = site_search_run($q, max(1, min(20, (int)($a['limit'] ?? 8))));
            $out = ['query' => $q, 'results' => []];
            foreach ($res['trades'] ?? [] as $t) $out['results'][] = ['type' => 'trade', 'title' => $t['name'], 'summary' => $t['full_name'] ?: $t['short_desc'], 'url' => $abs(trade_url($t))];
            foreach ($res['tests'] ?? [] as $c) $out['results'][] = ['type' => 'mock_test', 'title' => trim(($c['tname'] ? $c['tname'] . ' – ' : '') . $c['title']), 'questions' => (int)$c['questions'], 'minutes' => (int)$c['minutes'], 'url' => $abs(cbt_url($c))];
            foreach ($res['syllabus'] ?? [] as $s) $out['results'][] = ['type' => 'syllabus', 'title' => $s['trade_name'] . ' Syllabus', 'duration' => $s['duration'], 'pdf' => $abs($s['pdf_url']), 'url' => $abs('/syllabus/?q=' . rawurlencode($s['trade_name']))];
            foreach ($res['jobs'] ?? [] as $j) $out['results'][] = ['type' => 'job', 'title' => $j['title'], 'company' => company_name($j), 'last_date' => $j['last_date'], 'url' => $abs(job_url($j))];
            foreach ($res['pages'] ?? [] as $p) $out['results'][] = ['type' => 'article', 'title' => $p['title'], 'url' => $abs('/' . $p['slug'] . '/')];
            return $out;

        case 'list_trades':
            $rows = db()->query("SELECT * FROM trades WHERE status = 'published' ORDER BY kind DESC, sort_order, name")->fetchAll();
            return ['trades' => array_map(fn($t) => ['name' => $t['name'], 'slug' => $t['slug'], 'full_name' => $t['full_name'], 'kind' => $t['kind'] ?? 'trade',
                'duration' => $t['duration'], 'sector' => $t['sector'], 'url' => $abs(trade_url($t))], $rows)];

        case 'get_trade':
            $k = trim((string)($a['trade'] ?? ''));
            if ($k === '') throw new InvalidArgumentException('trade is required');
            $st = db()->prepare("SELECT * FROM trades WHERE status = 'published' AND (slug = ? OR LOWER(name) = LOWER(?) OR LOWER(full_name) = LOWER(?)) LIMIT 1");
            $st->execute([slugify($k), $k, $k]);
            if (!$t = $st->fetch()) {
                $st = db()->prepare("SELECT * FROM trades WHERE status = 'published' AND (name LIKE ? OR full_name LIKE ? OR slug LIKE ?) ORDER BY sort_order LIMIT 1");
                $st->execute(["%$k%", "%$k%", '%' . slugify($k) . '%']);
                if (!$t = $st->fetch()) throw new InvalidArgumentException('No trade found for "' . $k . '". Use list_trades to see all trades.');
            }
            $items = trade_items((int)$t['id']);
            $sections = [];
            foreach ($items as $sec => $rows) foreach ($rows as $r) {
                if (trim($r['url']) === '' || str_starts_with(trim($r['url']), '#')) continue;       // in-page jumps
                $sections[$sec][] = array_filter(['title' => trim(($r['level'] ?? '') . ' ' . $r['title']), 'subtitle' => mb_substr(strip_tags($r['subtitle']), 0, 200), 'url' => $abs($r['url'])]);
            }
            $st = db()->prepare("SELECT * FROM cbt_tests WHERE trade_id = ? AND status = 'published' ORDER BY created_at DESC LIMIT 50");
            $st->execute([$t['id']]);
            $tests = array_map(fn($c) => array_filter(['title' => trim(($c['level'] ?? '') . ' ' . $c['title']), 'kind' => ($c['kind'] ?? 'mock') === 'paper' ? 'previous_paper' : 'mock_test',
                'year' => $c['paper_year'] ?? '', 'questions' => (int)$c['questions'], 'minutes' => (int)$c['minutes'], 'url' => $abs(cbt_url($c))]), $st->fetchAll());
            return array_filter([
                'name' => $t['name'], 'full_name' => $t['full_name'], 'url' => $abs(trade_url($t)),
                'summary' => $t['short_desc'], 'description' => trim(preg_replace('/\s+/', ' ', strip_tags((string)$t['description']))),
                'duration' => $t['duration'], 'nsqf_level' => $t['nsqf_level'], 'sector' => $t['sector'], 'exam_pattern' => $t['exam_pattern'],
                'theory_notes' => notes_count((int)$t['id']) ? $abs(notes_url($t)) : '',
                'cbt_tests' => $tests, 'sections' => $sections,
            ], fn($v) => $v !== '' && $v !== []);

        case 'latest_jobs':
            $jobs = latest_jobs(max(1, min(30, (int)($a['limit'] ?? 10))), trim((string)($a['trade'] ?? '')));
            return ['jobs' => array_map(fn($j) => array_filter(['title' => $j['title'], 'company' => company_name($j), 'type' => $j['job_type'], 'trades' => $j['trades'],
                'location' => $j['location'], 'qualification' => $j['qualification'], 'vacancies' => $j['vacancies'], 'salary' => $j['salary_text'],
                'last_date' => $j['last_date'], 'posted' => substr((string)$j['posted_at'], 0, 10), 'url' => $abs(job_url($j))]), $jobs)];
    }
    throw new BadMethodCallException('Unknown tool: ' . $name);
}

/** Answer one JSON-RPC message; null for a notification (no answer). */
function mcp_handle($m, callable $abs): ?array
{
    if (!is_array($m) || ($m['jsonrpc'] ?? '') !== '2.0' || !is_string($m['method'] ?? null))
        return ['jsonrpc' => '2.0', 'id' => is_array($m) ? ($m['id'] ?? null) : null, 'error' => ['code' => -32600, 'message' => 'Invalid Request']];
    if (!array_key_exists('id', $m)) return null;                         // notification, e.g. notifications/initialized
    $id = $m['id'];
    $p = is_array($m['params'] ?? null) ? $m['params'] : [];
    $ok = fn($r) => ['jsonrpc' => '2.0', 'id' => $id, 'result' => $r];
    $err = fn(int $c, string $msg) => ['jsonrpc' => '2.0', 'id' => $id, 'error' => ['code' => $c, 'message' => $msg]];
    switch ($m['method']) {
        case 'initialize':
            $v = in_array($p['protocolVersion'] ?? '', MCP_PROTOCOLS, true) ? $p['protocolVersion'] : MCP_PROTOCOLS[1];
            return $ok(['protocolVersion' => $v, 'capabilities' => ['tools' => ['listChanged' => false]],
                'serverInfo' => ['name' => 'com.itiexam/mcp', 'title' => 'ITI Exam (ITIExam.com)', 'version' => MCP_VERSION, 'websiteUrl' => SITE_URL . '/'],
                'instructions' => 'ITIExam.com helps Indian ITI students: NCVT trades, free CBT mock tests, previous year papers, theory notes, syllabus and ITI jobs. '
                    . 'Use search_site for anything, list_trades / get_trade for a trade, latest_jobs for openings. Always give the user the page link.']);
        case 'ping': return $ok(new stdClass());
        case 'tools/list': return $ok(['tools' => mcp_tools()]);
        case 'tools/call':
            $name = (string)($p['name'] ?? '');
            if (!in_array($name, array_column(mcp_tools(), 'name'), true)) return $err(-32602, 'Unknown tool: ' . $name);
            try {
                $data = mcp_call($name, is_array($p['arguments'] ?? null) ? $p['arguments'] : [], $abs);
                return $ok(['content' => [['type' => 'text', 'text' => json_encode($data, JSON_UNESCAPED_SLASHES | JSON_UNESCAPED_UNICODE | JSON_PRETTY_PRINT)]], 'structuredContent' => $data, 'isError' => false]);
            } catch (InvalidArgumentException $e) {
                return $ok(['content' => [['type' => 'text', 'text' => $e->getMessage()]], 'isError' => true]);
            }
        case 'resources/list': return $ok(['resources' => []]);
        case 'prompts/list': return $ok(['prompts' => []]);
    }
    return $err(-32601, 'Method not found: ' . $m['method']);
}

$method = $_SERVER['REQUEST_METHOD'] ?? 'GET';
if ($method === 'OPTIONS') { http_response_code(204); exit; }
if (isset($_GET['card'])) mcp_json(mcp_card());
if ($method !== 'POST') {
    header('Allow: POST, OPTIONS');
    mcp_json(['jsonrpc' => '2.0', 'id' => null, 'error' => ['code' => -32000, 'message' => 'Use POST with a JSON-RPC message. Server card: ' . SITE_URL . '/.well-known/mcp/server-card.json']], 405);
}
$in = json_decode((string)file_get_contents('php://input', false, null, 0, 65536), true);
if ($in === null) mcp_json(['jsonrpc' => '2.0', 'id' => null, 'error' => ['code' => -32700, 'message' => 'Parse error']], 400);
header('Mcp-Protocol-Version: ' . (in_array($_SERVER['HTTP_MCP_PROTOCOL_VERSION'] ?? '', MCP_PROTOCOLS, true) ? $_SERVER['HTTP_MCP_PROTOCOL_VERSION'] : MCP_PROTOCOLS[1]));
if (is_array($in) && array_is_list($in) && $in) {                      // batch (protocol 2025-03-26)
    $out = array_values(array_filter(array_map(fn($m) => mcp_handle($m, $abs), array_slice($in, 0, 20))));
    if (!$out) { http_response_code(202); exit; }
    mcp_json($out);
}
$r = mcp_handle($in, $abs);
if ($r === null) { http_response_code(202); exit; }
mcp_json($r);
