<?php
// Réception du formulaire de devis 3DLife — envoie la demande (et le fichier joint) par e-mail.
header('Content-Type: application/json; charset=utf-8');

const DEST    = 'contact@3dlife.fr';      // adresse qui reçoit les demandes
const FROM    = 'contact@3dlife.fr';      // boîte mail existante du domaine (exigé par Hostinger)
const MAX_MO  = 20;
const EXT_OK  = ['stl','3mf','obj','step','stp','svg','png','jpg','jpeg','pdf'];

function fin($ok, $error = '') { echo json_encode(['ok' => $ok, 'error' => $error]); exit; }

if ($_SERVER['REQUEST_METHOD'] !== 'POST') fin(false, 'Méthode non autorisée.');
if (!empty($_POST['site'])) fin(true);   // robot (champ piège rempli) : on ignore sans le dire

$clean = fn($k, $max = 200) => trim(mb_substr(str_replace(["\r", "\n"], ' ', (string)($_POST[$k] ?? '')), 0, $max));
$nom     = $clean('nom');
$email   = filter_var(trim($_POST['email'] ?? ''), FILTER_VALIDATE_EMAIL);
$tel     = $clean('tel', 30);
$type    = $clean('type', 30);
$qte     = max(1, (int)($_POST['qte'] ?? 1));
$couleur = $clean('couleur');
$message = trim(mb_substr((string)($_POST['message'] ?? ''), 0, 5000));

if ($nom === '' || !$email || $message === '') fin(false, 'Renseignez votre nom, un e-mail valide et la description de votre projet.');
if (empty($_POST['rgpd'])) fin(false, "Cochez la case d'accord pour envoyer votre demande.");

$texte = "Nouvelle demande de devis depuis 3dlife.fr\n\n"
       . "Nom : $nom\nE-mail : $email\nTéléphone : " . ($tel ?: '—') . "\n"
       . "Demande : $type\nQuantité : $qte\nCouleurs / matière : " . ($couleur ?: '—') . "\n\n"
       . "Projet :\n$message\n";

$fichier = $_FILES['fichier'] ?? null;
$avecFichier = $fichier && $fichier['error'] !== UPLOAD_ERR_NO_FILE;
if ($avecFichier) {
    if ($fichier['error'] !== UPLOAD_ERR_OK) fin(false, "Le fichier n'a pas pu être reçu. Réessayez ou écrivez à " . DEST . '.');
    if ($fichier['size'] > MAX_MO * 1048576) fin(false, 'Le fichier dépasse ' . MAX_MO . ' Mo.');
    $ext = strtolower(pathinfo($fichier['name'], PATHINFO_EXTENSION));
    if (!in_array($ext, EXT_OK, true)) fin(false, 'Format de fichier non accepté. Formats possibles : ' . implode(', ', EXT_OK) . '.');
    $nomFichier = preg_replace('/[^A-Za-z0-9._-]/', '_', basename($fichier['name']));
}

$sujet = '=?UTF-8?B?' . base64_encode("Devis $type – $nom") . '?=';
$entetes = "From: 3DLife <" . FROM . ">\r\nReply-To: $email\r\nMIME-Version: 1.0\r\n";

if ($avecFichier) {
    $b = 'b' . bin2hex(random_bytes(12));
    $entetes .= "Content-Type: multipart/mixed; boundary=\"$b\"";
    $corps  = "--$b\r\nContent-Type: text/plain; charset=UTF-8\r\nContent-Transfer-Encoding: base64\r\n\r\n"
            . chunk_split(base64_encode($texte)) . "\r\n"
            . "--$b\r\nContent-Type: application/octet-stream; name=\"$nomFichier\"\r\n"
            . "Content-Transfer-Encoding: base64\r\nContent-Disposition: attachment; filename=\"$nomFichier\"\r\n\r\n"
            . chunk_split(base64_encode(file_get_contents($fichier['tmp_name']))) . "\r\n--$b--";
} else {
    $entetes .= "Content-Type: text/plain; charset=UTF-8\r\nContent-Transfer-Encoding: base64";
    $corps = chunk_split(base64_encode($texte));
}

if (!mail(DEST, $sujet, $corps, $entetes, '-f' . FROM)) fin(false, "La demande n'a pas pu être envoyée. Écrivez directement à " . DEST . '.');
fin(true);
