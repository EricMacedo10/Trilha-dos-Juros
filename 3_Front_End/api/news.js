const https = require('https');
const { URL } = require('url');

// Allowlist de domínios confiáveis para mitigar Server-Side Request Forgery (SSRF)
const ALLOWED_DOMAINS = [
    'infomoney.com.br',
    'globo.com',
    'ebc.com.br',
    'estadao.com.br',
    'bcb.gov.br',
    'valor.globo.com'
];

function isAllowedUrl(rawUrl) {
    try {
        const parsed = new URL(rawUrl);
        // Exige protocolo HTTPS estrito
        if (parsed.protocol !== 'https:') return false;

        // Bloqueia IPs privados, localhost e loopback
        const hostname = parsed.hostname.toLowerCase();
        if (
            hostname === 'localhost' ||
            hostname === '127.0.0.1' ||
            hostname.startsWith('10.') ||
            hostname.startsWith('192.168.') ||
            hostname.startsWith('169.254.') ||
            hostname === '0.0.0.0'
        ) {
            return false;
        }

        // Verifica se o hostname pertence à allowlist
        return ALLOWED_DOMAINS.some(domain => hostname === domain || hostname.endsWith('.' + domain));
    } catch {
        return false;
    }
}

module.exports = async (req, res) => {
    const { url } = req.query;

    if (!url) {
        return res.status(400).json({ error: 'URL do feed e obrigatoria' });
    }

    if (!isAllowedUrl(url)) {
        return res.status(403).json({ error: 'Dominio nao autorizado pelo guardiao de seguranca (SSRF Protection)' });
    }

    const options = {
        headers: {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/121.0.0.0 Safari/537.36',
            'Accept': 'application/xml, text/xml, */*'
        },
        timeout: 6000
    };

    return new Promise((resolve) => {
        const request = https.get(url, options, (apiRes) => {
            let data = '';

            apiRes.on('data', (chunk) => {
                data += chunk;
            });

            apiRes.on('end', () => {
                try {
                    res.setHeader('Access-Control-Allow-Origin', '*');
                    res.setHeader('Content-Type', 'application/xml');
                    res.setHeader('Cache-Control', 's-maxage=600, stale-while-revalidate=1200');
                    
                    res.status(200).send(data);
                    resolve();
                } catch (e) {
                    res.status(500).json({ error: 'Erro ao processar feed' });
                    resolve();
                }
            });

        });

        request.on('error', (err) => {
            res.status(500).json({ error: 'Falha na conexao com o feed' });
            resolve();
        });

        request.on('timeout', () => {
            request.destroy();
            res.status(504).json({ error: 'Timeout no feed' });
            resolve();
        });
    });
};

