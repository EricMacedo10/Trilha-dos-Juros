/**
 * YouTube Service — Trilha dos Juros (v2.0)
 *
 * Módulo com duas responsabilidades:
 *   1. Lives da Ágora (youtube_lives.json) — atualizado automaticamente pelo GitHub Actions
 *   2. Vídeos Curados (youtube_videos.json) — curadoria manual do administrador
 */

const YouTubeService = (() => {

    const AWS_LIVES_URL     = 'https://vn08xobog4.execute-api.us-east-1.amazonaws.com/v1/lives';
    const FALLBACK_LIVES_URL = 'youtube_lives.json';
    const VIDEOS_URL         = 'youtube_videos.json';

    // Estado interno
    let livesData  = [];
    let videosData = [];
    let videoAtivo = 0;

    // ========================================================
    // Utilitários Compartilhados
    // ========================================================

    /** URL de embed com parâmetros de UX premium (privacy-enhanced) */
    function buildEmbedUrl(videoId) {
        const params = new URLSearchParams({
            rel: '0',
            modestbranding: '1',
            color: 'white',
            playsinline: '1'
        });
        return `https://www.youtube-nocookie.com/embed/${videoId}?${params.toString()}`;
    }

    /** URL de thumbnail via API pública do YouTube */
    function buildThumbnailUrl(videoId) {
        return `https://img.youtube.com/vi/${videoId}/mqdefault.jpg`;
    }

    /** Escapa strings para injeção segura no DOM */
    function escapeHtml(str) {
        if (!str) return '';
        return String(str)
            .replace(/&/g, '&amp;')
            .replace(/</g, '&lt;')
            .replace(/>/g, '&gt;')
            .replace(/"/g, '&quot;')
            .replace(/'/g, '&#039;');
    }

    /** Carrega um JSON remoto com cache-bust */
    async function loadJson(url) {
        const res = await fetch(`${url}?cb=${Date.now()}`);
        if (!res.ok) throw new Error(`HTTP ${res.status} ao carregar ${url}`);
        return res.json();
    }

    // ========================================================
    // Seção 1 — Lives da Ágora Investimentos (Dual-Engine)
    // ========================================================

    async function loadLives() {
        // 1. Tenta carregar da nuvem AWS Serverless (dados em tempo real atualizados via EventBridge)
        try {
            const controller = new AbortController();
            const timeoutId = setTimeout(() => controller.abort(), 4000);
            const res = await fetch(`${AWS_LIVES_URL}?cb=${Date.now()}`, { signal: controller.signal });
            clearTimeout(timeoutId);

            if (res.ok) {
                const data = await res.json();
                if (data && Array.isArray(data.lives) && data.lives.length > 0) {
                    livesData = data.lives;
                    console.log('[YouTubeService] Lives carregadas com sucesso via AWS Serverless API');
                    return { lives: livesData, date: data._date || '' };
                }
            }
        } catch (awsErr) {
            console.warn('[YouTubeService] AWS API indisponível ou lenta, acionando fallback estático:', awsErr.message || awsErr);
        }

        // 2. Fallback estático transparente (alta disponibilidade offline/rede lenta)
        try {
            const data = await loadJson(FALLBACK_LIVES_URL);
            livesData = data.lives || [];
            console.log('[YouTubeService] Lives carregadas via fallback estático');
            return { lives: livesData, date: data._date || '' };
        } catch (e) {
            console.warn('[YouTubeService] Falha ao carregar fallback de lives:', e);
            return { lives: [], date: '' };
        }
    }

    function renderLives(container, date) {
        if (!container) return;

        if (livesData.length === 0) {
            container.innerHTML = `
                <div class="yt-empty-state">
                    <i class="ph ph-broadcast" style="font-size:2rem;color:var(--text-muted);"></i>
                    <p>Nenhuma live disponível no momento.</p>
                </div>`;
            return;
        }

        const dateLabel = date ? ` — ${date}` : '';

        // Card CTA fixo — Parceria Oficial SGA & Ágora Investimentos (Imagem Dark Mode Ágora)
        const ctaCard = `
            <a class="yt-live-card yt-cta-card" 
               href="https://cadastro.agorainvest.com.br/agente/701"
               target="_blank"
               rel="noopener noreferrer"
               title="Abra sua conta na Ágora via SGA Investimentos"
               onclick="if(typeof gtag!=='undefined'){gtag('event','clique_card_agora_sga',{'event_category':'CTA','event_label':'SGA_Agora_701','value':1});}">
                <div class="yt-live-thumb-wrapper">
                    <img
                        src="assets/%C3%81gora_Investimentos_logo_dark_mode_202607281200.jpeg"
                        alt="Abra sua Conta Ágora Investimentos & SGA"
                        loading="lazy"
                        style="object-fit:cover; object-position:center;"
                        onerror="this.src='assets/logo_trilha.png';this.style.objectFit='contain';this.style.padding='1rem';">
                    <div class="yt-live-overlay" style="background:linear-gradient(to top,rgba(0,0,0,0.55) 0%,transparent 60%);">
                        <div class="yt-live-badge" style="background:linear-gradient(135deg,#10b981,#059669); border-color:#10b981;">
                            <span class="yt-live-dot" style="background:#fff;"></span>ABRA SUA CONTA
                        </div>
                    </div>
                </div>

                <div class="yt-live-info">
                    <span class="yt-live-tag" style="color:#10b981; border-color:rgba(16, 185, 129, 0.3);">SGA Investimentos (Cód: 701)</span>
                    <p class="yt-live-title">Abra sua Conta na Ágora</p>
                    <p class="yt-live-topic" style="color:#10b981;">Assessoria Exclusiva & Isenção</p>
                    <p class="yt-live-desc">Abra sua conta de investimentos vinculada à SGA e tenha assessoria dedicada para seu patrimônio.</p>
                    <span style="
                        display:inline-flex; align-items:center; justify-content:center; gap:0.4rem;
                        margin-top:auto; padding:0.45rem 0.9rem;
                        background:linear-gradient(135deg, #10b981, #059669);
                        color:#fff; font-size:0.75rem; font-weight:700;
                        border-radius:6px; letter-spacing:0.04em;
                        box-shadow:0 0 12px rgba(16, 185, 129, 0.35);
                        width:100%; text-align:center; transition:all 0.2s;">
                        ABRIR CONTA GRATUITA →
                    </span>
                </div>
            </a>`;

        container.innerHTML = `
            <div class="yt-lives-header">
                <span class="yt-lives-date">${dateLabel}</span>
            </div>
            <div class="yt-lives-grid">
                ${livesData.map(live => {
                    const hasDynamicTopic = live.tema_do_dia && live.tema_do_dia.trim().toLowerCase() !== live.titulo_display.trim().toLowerCase();
                    const topicText = hasDynamicTopic ? `“${escapeHtml(live.tema_do_dia)}”` : '';
                    const fullModalTitle = hasDynamicTopic
                        ? `${live.titulo_display} — ${live.tema_do_dia}`
                        : (live.titulo_completo || live.titulo_display);

                    return `
                    <div class="yt-live-card" data-video-id="${live.video_id}" data-modal-title="${escapeHtml(fullModalTitle)}" title="Abrir ${escapeHtml(fullModalTitle)}">
                        <div class="yt-live-thumb-wrapper">
                            <img
                                src="${buildThumbnailUrl(live.video_id)}"
                                alt="${escapeHtml(live.titulo_display)}"
                                loading="lazy"
                                onerror="this.src='assets/logo_trilha.png';this.style.objectFit='contain';this.style.padding='1rem';">
                            <div class="yt-live-overlay">
                                <div class="yt-live-badge">
                                    <span class="yt-live-dot"></span>AO VIVO
                                </div>
                                <div class="yt-live-play-btn">
                                    <i class="ph-fill ph-play-circle"></i>
                                </div>
                            </div>
                        </div>
                        <div class="yt-live-info">
                            <span class="yt-live-tag">${live.categoria_label}</span>
                            <p class="yt-live-title">${escapeHtml(live.titulo_display)}</p>
                            <p class="yt-live-topic" title="${escapeHtml(live.tema_do_dia || '')}">${topicText || '&nbsp;'}</p>
                            <p class="yt-live-desc">${escapeHtml(live.descricao)}</p>
                        </div>
                    </div>
                `;}).join('')}
                ${ctaCard}
            </div>
        `;

        // Bind: clique em cada card abre o modal do player
        container.querySelectorAll('.yt-live-card:not(.yt-cta-card)').forEach(card => {
            card.addEventListener('click', () => {
                const videoId = card.dataset.videoId;
                const modalTitle = card.dataset.modalTitle || card.querySelector('.yt-live-title')?.textContent || '';
                if (videoId) openLiveModal(videoId, modalTitle);
            });
        });
    }

    function openLiveModal(videoId, titulo) {
        // Cria (ou reutiliza) modal global de player
        let modal = document.getElementById('yt-live-modal');
        if (!modal) {
            modal = document.createElement('div');
            modal.id = 'yt-live-modal';
            modal.innerHTML = `
                <div class="yt-modal-backdrop"></div>
                <div class="yt-modal-box">
                    <div class="yt-modal-header">
                        <span id="yt-modal-title"></span>
                        <button id="yt-modal-close" aria-label="Fechar">
                            <i class="ph ph-x"></i>
                        </button>
                    </div>
                    <div class="yt-modal-player">
                        <iframe id="yt-modal-iframe"
                            allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture"
                            allowfullscreen
                            style="width:100%;height:100%;border:0;border-radius:0 0 12px 12px;">
                        </iframe>
                    </div>
                </div>`;
            document.body.appendChild(modal);

            // Fecha ao clicar no backdrop ou no botão X
            modal.querySelector('.yt-modal-backdrop').addEventListener('click', closeLiveModal);
            modal.querySelector('#yt-modal-close').addEventListener('click', closeLiveModal);
            // Fecha com ESC
            document.addEventListener('keydown', e => { if (e.key === 'Escape') closeLiveModal(); });
        }

        document.getElementById('yt-modal-title').textContent = titulo;
        document.getElementById('yt-modal-iframe').src = buildEmbedUrl(videoId) + '&autoplay=1';
        modal.classList.add('active');
        document.body.style.overflow = 'hidden';
    }

    function closeLiveModal() {
        const modal = document.getElementById('yt-live-modal');
        if (!modal) return;
        modal.classList.remove('active');
        document.body.style.overflow = '';
        // Para o vídeo limpando o src
        const iframe = document.getElementById('yt-modal-iframe');
        if (iframe) iframe.src = '';
    }

    // ========================================================
    // Seção 2 — Vídeos Curados (Playlist)
    // ========================================================

    async function loadVideos() {
        try {
            const data = await loadJson(VIDEOS_URL);
            // Filtra os placeholders não preenchidos
            videosData = (data.videos || []).filter(v =>
                v.id && !v.id.startsWith('placeholder_')
            );
            return videosData;
        } catch (e) {
            console.warn('[YouTubeService] Falha ao carregar youtube_videos.json:', e);
            return [];
        }
    }

    function renderPlayer(video) {
        const playerContainer = document.getElementById('yt-player-container');
        if (!playerContainer) return;

        const coverSrc = video.id === 'Y5v08OyIYkU' ? 'assets/youtube_cover.png' : buildThumbnailUrl(video.id);
        const titleMain = video.titulo.split('|')[0] ? video.titulo.split('|')[0].trim() : video.titulo;
        const titleSub = video.titulo.split('|')[1] ? video.titulo.split('|')[1].replace('-', '·').trim() : (video.categoria_label || 'Vídeo Educacional');

        playerContainer.innerHTML = `
            <div class="youtube-preview-card" style="width:100%; height:100%; cursor:pointer; position:relative; overflow:hidden; border-radius:12px;">
                <!-- Custom Cover Image -->
                <img src="${coverSrc}" alt="${video.titulo}" style="width:100%; height:100%; object-fit:cover;">
                
                <!-- Glassmorphic Title Overlay -->
                <div class="header-overlay">
                    <div style="width: 32px; height: 32px; border-radius: 50%; background: #004d40; border: 1px solid var(--neon-green); display: flex; align-items: center; justify-content: center; box-shadow: 0 0 10px rgba(16,185,129,0.3);">
                        <i class="ph-bold ph-chart-line" style="color: var(--neon-green); font-size: 1.1rem;"></i>
                    </div>
                    <div style="display: flex; flex-direction: column;">
                        <span style="color: #fff; font-family: 'Outfit', sans-serif; font-weight: 600; font-size: 0.95rem; text-shadow: 0 2px 4px rgba(0,0,0,0.5); line-height: 1.2;">${titleMain}</span>
                        <span style="color: rgba(255,255,255,0.7); font-size: 0.75rem; text-shadow: 0 1px 2px rgba(0,0,0,0.5);">${titleSub}</span>
                    </div>
                </div>

                <!-- Glowing Premium Play Button -->
                <div class="play-btn-wrapper">
                    <i class="ph-fill ph-play"></i>
                </div>

                <!-- Bottom Badge -->
                <div class="bottom-badge">
                    <i class="ph ph-youtube-logo" style="color: #ff0000; font-size: 1.1rem;"></i>
                    <span style="color: #fff; font-size: 0.7rem; font-weight: 500; font-family: 'Outfit', sans-serif;">Assista no YouTube</span>
                </div>
            </div>`;

        const previewCard = playerContainer.querySelector('.youtube-preview-card');
        if (previewCard) {
            previewCard.addEventListener('click', () => {
                playerContainer.innerHTML = `
                    <iframe
                        src="${buildEmbedUrl(video.id)}&autoplay=1"
                        title="${video.titulo}"
                        allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share"
                        allowfullscreen
                        loading="lazy"
                        style="width:100%;height:100%;border:0;border-radius:12px;">
                    </iframe>`;
            });
        }

        const elTitulo  = document.getElementById('yt-video-titulo');
        const elDesc    = document.getElementById('yt-video-desc');
        const elCateg   = document.getElementById('yt-video-categoria');
        if (elTitulo)  elTitulo.textContent  = video.titulo;
        if (elDesc)    elDesc.textContent    = video.descricao_curta || '';
        if (elCateg)   elCateg.textContent   = video.categoria_label || '';
    }

    function renderPlaylist() {
        const playlistEl = document.getElementById('yt-playlist');
        // Se houver 1 ou nenhum vídeo, esconde a playlist para evitar redundância (mostrar o mesmo vídeo na lista e no player principal)
        if (!playlistEl || videosData.length <= 1) {
            if (playlistEl) playlistEl.style.display = 'none';
            return;
        }
        playlistEl.style.display = 'flex';

        playlistEl.innerHTML = videosData.map((v, idx) => `
            <div class="yt-playlist-item ${idx === videoAtivo ? 'active' : ''}" data-idx="${idx}" title="${v.titulo}">
                <div class="yt-thumb-wrapper">
                    <img src="${buildThumbnailUrl(v.id)}" alt="${v.titulo}" loading="lazy"
                         onerror="this.src='assets/logo_trilha.png'">
                    <div class="yt-play-overlay"><i class="ph-fill ph-play-circle"></i></div>
                </div>
                <div class="yt-playlist-info">
                    <span class="yt-playlist-tag">${v.categoria_label || 'Vídeo'}</span>
                    <p class="yt-playlist-title">${v.titulo}</p>
                </div>
            </div>`
        ).join('');

        playlistEl.querySelectorAll('.yt-playlist-item').forEach(item => {
            item.addEventListener('click', () => {
                const idx = parseInt(item.dataset.idx);
                if (idx === videoAtivo) return;
                videoAtivo = idx;
                renderPlayer(videosData[videoAtivo]);
                playlistEl.querySelectorAll('.yt-playlist-item').forEach(el => el.classList.remove('active'));
                item.classList.add('active');
            });
        });
    }

    function renderEmptyState(container) {
        if (!container) return;
        container.innerHTML = `
            <div class="yt-empty-state">
                <i class="ph ph-video-camera-slash" style="font-size:2.5rem;color:var(--text-muted);"></i>
                <p>Nenhum vídeo cadastrado.</p>
                <small>Edite <code>youtube_videos.json</code> com os IDs dos vídeos desejados.</small>
            </div>`;
    }

    // ========================================================
    // Init Principal
    // ========================================================

    async function init() {
        // --- Lives da Ágora ---
        const livesContainer = document.getElementById('yt-agora-lives');
        if (livesContainer) {
            const { lives, date } = await loadLives();
            renderLives(livesContainer, date);
        }

        // --- Curadoria de Vídeos ---
        const centralSection = document.getElementById('youtube-central');
        if (centralSection) {
            await loadVideos();
            if (videosData.length === 0) {
                renderEmptyState(centralSection.querySelector('.yt-content-area') || centralSection);
            } else {
                renderPlayer(videosData[videoAtivo]);
                renderPlaylist();
            }
        }
    }

    return { init };

})();

document.addEventListener('DOMContentLoaded', () => YouTubeService.init());
