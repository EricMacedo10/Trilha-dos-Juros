/**
 * trigger-editorial.js — Endpoint Descontinuado (Migração AWS Serverless)
 *
 * Os workflows legados do GitHub Actions (editorial-morning.yml, editorial-coffee.yml,
 * editorial-evening.yml) foram migrados para a AWS Lambda `editorial_runner`
 * orquestrada via Amazon EventBridge.
 *
 * Segurança:
 *   - Fail-closed estrito: exige CRON_SECRET configurado e correspondente via header.
 *   - Retorna 410 Gone para chamadas autenticadas, evitando disparos legados quebrados.
 */

const crypto = require('crypto');

function safeCompare(a, b) {
    if (typeof a !== 'string' || typeof b !== 'string') return false;
    const bufA = Buffer.from(a);
    const bufB = Buffer.from(b);
    if (bufA.length !== bufB.length) return false;
    return crypto.timingSafeEqual(bufA, bufB);
}

module.exports = async (req, res) => {
    res.setHeader('Cache-Control', 'no-store');

    if (req.method === 'OPTIONS') {
        return res.status(204).end();
    }

    if (req.method !== 'POST') {
        return res.status(405).json({ error: 'Metodo nao permitido.' });
    }

    // Fail-closed: bloqueia sempre se CRON_SECRET não estiver configurado ou não conferir
    const expectedSecret = process.env.CRON_SECRET;
    const providedSecret = req.headers['x-cron-secret'];
    if (!expectedSecret || !safeCompare(String(providedSecret || ''), expectedSecret)) {
        return res.status(401).json({ error: 'Nao autorizado.' });
    }

    return res.status(410).json({
        error: 'Endpoint descontinuado.',
        message: 'O motor editorial foi migrado para AWS Lambda (editorial_runner) via EventBridge.'
    });
};
