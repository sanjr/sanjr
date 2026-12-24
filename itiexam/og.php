<?php
/* /og/<key>.jpg – the share picture of one page (WhatsApp, Facebook, X, LinkedIn link previews).
   The page saves what to draw in data/og/<key>.json; the picture is drawn once and kept next to it. */
require __DIR__ . '/includes/config.php';
require __DIR__ . '/includes/agent.php';

$key = (string)($_GET['k'] ?? '');
$spec = preg_match('/^[a-f0-9]{16}$/', $key) && is_file($f = og_dir() . "/$key.json") ? json_decode((string)file_get_contents($f), true) : null;
if (!is_array($spec) || !function_exists('imagettftext')) {         // unknown picture: the general site banner
    header('Location: ' . SITE_URL . '/assets/img/og-itiexam.jpg?v=1', true, 302);
    exit;
}
$jpg = og_dir() . "/$key.jpg";
if (!is_file($jpg)) {
    $im = og_card_render($spec + ['title' => '', 'sub' => '', 'kind' => '']);
    imageinterlace($im, true);
    imagejpeg($im, $jpg . '.tmp', 86);
    @rename($jpg . '.tmp', $jpg);
}
header('Content-Type: image/jpeg');
header('Cache-Control: public, max-age=2592000, immutable');
header('Content-Length: ' . filesize($jpg));
header('X-Robots-Tag: noindex');
readfile($jpg);
