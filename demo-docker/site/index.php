<!DOCTYPE html>
<html lang="fr">
<head>
    <meta charset="UTF-8">
    <title>Démo Docker</title>
    <style>
        body { font-family: sans-serif; max-width: 600px; margin: 60px auto; }
        code { background: #eee; padding: 2px 6px; }
    </style>
</head>
<body>
    <h1>Bonjour depuis Docker !</h1>
    <p>Cette page est générée par PHP <code><?= phpversion() ?></code>.</p>
    <p>Conteneur : <code><?= gethostname() ?></code></p>
    <p>Heure du serveur : <code><?= date('H:i:s') ?></code></p>
</body>
</html>
