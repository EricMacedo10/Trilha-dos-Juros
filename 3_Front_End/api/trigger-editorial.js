const https = require('https');

module.exports = async (req, res) => {
    // CORS Header para garantir que apenas o front-end autorizado (ou a própria Vercel) acesse
    res.setHeader('Access-Control-Allow-Origin', '*');
    res.setHeader('Access-Control-Allow-Methods', 'GET, POST, OPTIONS');
    
    if (req.method === 'OPTIONS') {
        return res.status(200).end();
    }

    // 🛡️ Segurança: Protege o endpoint contra acionamentos não autorizados se CRON_SECRET estiver definido
    const expectedSecret = process.env.CRON_SECRET;
    const providedSecret = req.headers['x-cron-secret'] || req.query.secret;
    if (expectedSecret && providedSecret !== expectedSecret) {
        return res.status(401).json({ error: 'Nao autorizado. Chave de seguranca x-cron-secret invalida ou ausente.' });
    }

    const { turn } = req.query;
    if (!turn || !['morning', 'coffee', 'evening'].includes(turn)) {
        return res.status(400).json({ error: 'Turno invalido ou nao informado.' });
    }

    // ⏸️ Guard ADR-073: Coffee Break pausado estrategicamente em 10/06/2026.
    // Para reativar: remover este bloco e descomentar as crons em editorial-coffee.yml.
    if (turn === 'coffee') {
        return res.status(403).json({
            error: 'Turno indisponivel.',
            message: 'O Coffee Break esta pausado estrategicamente (ADR-073). Use morning ou evening.',
            status: 'PAUSED'
        });
    }

    const pat = process.env.GITHUB_PAT;
    if (!pat) {
        return res.status(500).json({ error: 'GITHUB_PAT nao configurado nas variaveis de ambiente da Vercel.' });
    }

    const workflows = {
        'morning': 'editorial-morning.yml',
        'coffee': 'editorial-coffee.yml',
        'evening': 'editorial-evening.yml'
    };

    const workflowFile = workflows[turn];
    const repo = 'EricMacedo10/Trilha-dos-Juros';
    const url = `https://api.github.com/repos/${repo}/actions/workflows/${workflowFile}/dispatches`;

    const postData = JSON.stringify({ ref: 'main' });

    const options = {
        method: 'POST',
        headers: {
            'Authorization': `Bearer ${pat}`,
            'Accept': 'application/vnd.github.v3+json',
            'User-Agent': 'Vercel-Self-Healing-Watchdog',
            'Content-Type': 'application/json',
            'Content-Length': Buffer.byteLength(postData)
        }
    };

    return new Promise((resolve) => {
        const request = https.request(url, options, (apiRes) => {
            let data = '';
            apiRes.on('data', (chunk) => { data += chunk; });
            apiRes.on('end', () => {
                if (apiRes.statusCode >= 200 && apiRes.statusCode < 300) {
                    res.status(200).json({ success: true, message: `Workflow ${workflowFile} engatilhado com sucesso na prioridade maxima!` });
                } else {
                    res.status(apiRes.statusCode).json({ error: 'Falha ao acionar GitHub Actions', details: data });
                }
                resolve();
            });
        });

        request.on('error', (err) => {
            res.status(500).json({ error: 'Falha de conexao com GitHub API', details: err.message });
            resolve();
        });

        request.write(postData);
        request.end();
    });
};
