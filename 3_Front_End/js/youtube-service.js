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

        // Card CTA fixo — Parceria Oficial SGA & Ágora Investimentos (HTML/CSS Nativo para Compliance)
        const ctaCard = `
            <a class="yt-live-card yt-cta-card" 
               href="https://cadastro.agorainvest.com.br/agente/701"
               target="_blank"
               rel="noopener noreferrer"
               title="Abra sua conta na Ágora via SGA Investimentos"
               onclick="typeof gtag!=='undefined'&&gtag('event','click',{event_category:'CTA',event_label:'SGA_Agora_Card'})">
                <div class="yt-live-thumb-wrapper" style="
                    background: linear-gradient(135deg, rgba(15, 23, 42, 0.95) 0%, rgba(2, 6, 23, 0.98) 100%);
                    display: flex; flex-direction: column; align-items: center; justify-content: center;
                    padding: 1rem; position: relative; border-bottom: 1px solid rgba(255, 255, 255, 0.08);
                ">
                    <!-- Glow decorativo de fundo -->
                    <div style="position:absolute; width:120px; height:120px; background:rgba(245, 158, 11, 0.12); filter:blur(40px); border-radius:50%; top:10%; left:15%; pointer-events:none;"></div>
                    <div style="position:absolute; width:120px; height:120px; background:rgba(16, 185, 129, 0.12); filter:blur(40px); border-radius:50%; bottom:10%; right:15%; pointer-events:none;"></div>
                    
                    <div class="yt-live-badge" style="position:absolute; top:8px; left:8px; background:rgba(15, 23, 42, 0.85); border:1px solid rgba(245, 158, 11, 0.4); backdrop-filter:blur(8px);">
                        <span class="yt-live-dot" style="background:#f59e0b;"></span>ABRA SUA CONTA
                    </div>

                    <!-- Marcas Oficiais SGA x ÁGORA -->
                    <div style="display:flex; align-items:center; justify-content:center; gap:1.2rem; width:100%; z-index:2; margin-top:0.6rem;">
                        <!-- Logo SGA -->
                        <div style="background:rgba(255,255,255,0.03); border:1px solid rgba(245, 158, 11, 0.3); border-radius:8px; padding:0.5rem 0.8rem; display:flex; align-items:center; justify-content:center; backdrop-filter:blur(10px); box-shadow:0 4px 15px rgba(0,0,0,0.3);">
                            <span style="font-family:'Outfit',sans-serif; font-weight:800; font-size:1.1rem; color:#f59e0b; letter-spacing:-0.02em;">SGA <span style="font-weight:300; font-size:0.75rem; color:#d1d5db; display:block; margin-top:-3px; letter-spacing:0.05em;">INVEST</span></span>
                        </div>

                        <span style="color:rgba(255,255,255,0.3); font-size:1.2rem; font-weight:300;">+</span>

                        <!-- Logo Ágora -->
                        <div style="background:rgba(255,255,255,0.03); border:1px solid rgba(16, 185, 129, 0.3); border-radius:8px; padding:0.5rem 0.8rem; display:flex; align-items:center; justify-content:center; backdrop-filter:blur(10px); box-shadow:0 4px 15px rgba(0,0,0,0.3);">
                            <span style="font-family:'Outfit',sans-serif; font-weight:700; font-size:1.05rem; color:#34d399; letter-spacing:0.08em;">ÁGORA <span style="font-weight:300; font-size:0.65rem; color:#9ca3af; display:block; margin-top:-3px; letter-spacing:0.1em;">INVESTIMENTOS</span></span>
                        </div>
                    </div>
                </div>

                <div class="yt-live-info" style="gap:0.4rem;">
                    <span class="yt-live-tag" style="color:#10b981; border-color:rgba(16, 185, 129, 0.3);">SGA Investimentos (Cód: 701)</span>
                    <p class="yt-live-title">Assessoria Exclusiva Ágora</p>
                    <p class="yt-live-desc">Abra sua conta de investimentos e conte com suporte especializado da equipe SGA.</p>
                    <span style="
                        display:inline-flex; align-items:center; justify-content:center; gap:0.4rem;
                        margin-top:0.2rem; padding:0.45rem 0.9rem;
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
                ${ctaCard}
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
