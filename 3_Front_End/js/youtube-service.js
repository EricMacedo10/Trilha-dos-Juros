/**
 * YouTube Service — Trilha dos Juros (v2.0)
 *
 * Módulo com duas responsabilidades:
 *   1. Lives da Ágora (youtube_lives.json) — atualizado automaticamente pelo GitHub Actions
 *   2. Vídeos Curados (youtube_videos.json) — curadoria manual do administrador
 */

const YouTubeService = (() => {

    const LIVES_URL  = 'youtube_lives.json';
    const VIDEOS_URL = 'youtube_videos.json';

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

    /** Carrega um JSON remoto com cache-bust */
    async function loadJson(url) {
        const res = await fetch(`${url}?cb=${Date.now()}`);
        if (!res.ok) throw new Error(`HTTP ${res.status} ao carregar ${url}`);
        return res.json();
    }

    // ========================================================
    // Seção 1 — Lives da Ágora Investimentos
    // ========================================================

    async function loadLives() {
        try {
            const data = await loadJson(LIVES_URL);
            livesData = data.lives || [];
            return { lives: livesData, date: data._date || '' };
        } catch (e) {
            console.warn('[YouTubeService] Falha ao carregar youtube_lives.json:', e);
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
        container.innerHTML = `
            <div class="yt-lives-header">
                <span class="yt-lives-date">${dateLabel}</span>
            </div>
            <div class="yt-lives-grid">
                ${livesData.map(live => `
                    <div class="yt-live-card" data-video-id="${live.video_id}" title="Abrir ${live.titulo_display}">
                        <div class="yt-live-thumb-wrapper">
                            <img
                                src="${buildThumbnailUrl(live.video_id)}"
                                alt="${live.titulo_display}"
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
                            <p class="yt-live-title">${live.titulo_display}</p>
                            <p class="yt-live-desc">${live.descricao}</p>
                        </div>
                    </div>
                `).join('')}
            </div>
        `;

        // Bind: clique em cada card abre o modal do player
        container.querySelectorAll('.yt-live-card').forEach(card => {
            card.addEventListener('click', () => {
                const videoId = card.dataset.videoId;
                if (videoId) openLiveModal(videoId, card.querySelector('.yt-live-title')?.textContent || '');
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

        playerContainer.innerHTML = `
            <iframe
                src="${buildEmbedUrl(video.id)}"
                title="${video.titulo}"
                allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share"
                allowfullscreen
                loading="lazy"
                style="width:100%;height:100%;border:0;border-radius:12px;">
            </iframe>`;

        const elTitulo  = document.getElementById('yt-video-titulo');
        const elDesc    = document.getElementById('yt-video-desc');
        const elCateg   = document.getElementById('yt-video-categoria');
        if (elTitulo)  elTitulo.textContent  = video.titulo;
        if (elDesc)    elDesc.textContent    = video.descricao_curta || '';
        if (elCateg)   elCateg.textContent   = video.categoria_label || '';
    }

    function renderPlaylist() {
        const playlistEl = document.getElementById('yt-playlist');
        if (!playlistEl || videosData.length === 0) {
            if (playlistEl) playlistEl.innerHTML = '';
            return;
        }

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
