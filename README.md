# Nova-Store

Signed, PR-reviewed application catalog for
[Nova](https://github.com/Teknoloji-Filozoflari/Nova).

Contributors add apps here; Nova fetches **signed** release artifacts only and
falls back to the last trusted catalog if verification fails.

**971 apps** across 21 categories · Trust A 737 · B 7 · C 138 · D 89

> Catalog entries below are generated from `apps/**/*.toml` (name, short
> description, upstream link). Install methods and trust classes live in those
> TOML files — this README is a browsable index, not a second source of truth.

**Kendi aracını eklemek ister misin?** [Kendi aracını ekle](docs/kendi-aracini-ekle.md) rehberine bak ya da [Araç öner](https://github.com/Teknoloji-Filozoflari/Nova-Store/issues/new?template=arac-oner.yml) formunu doldur.

## How Nova consumes the signed Release

Nova’s Magaza remote client (`src/store/remote.rs`) downloads from
`releases/latest`:

| Asset | Role |
|-------|------|
| `store-catalog.toml` | Aggregated catalog in Nova `[[apps]]` shape |
| `store-catalog.toml.minisig` | minisign signature (pinned pubkey in Nova) |

On verify failure / 404, Nova keeps the last trusted disk copy or the
embedded `assets/store` snapshot (`KeptTrusted`). Override URLs with
`NOVA_STORE_CATALOG_URL` / `NOVA_STORE_CATALOG_SIG_URL`.

**Maintainers — first signed cut after merge:**

1. Set Actions secret `MINISIGN_SECRET_KEY` to the secret key matching
   [`keys/minisign.pub`](keys/minisign.pub) (same base64 pin as Nova).
2. Optional dry-run: Actions → **Publish signed catalog** → Run workflow
   (`dry_run=true` by default) — builds unsigned artifacts, no Release.
3. Tag and push: `git tag -a catalog-v0.1.0 -m "catalog v0.1.0" && git push origin catalog-v0.1.0`
4. Confirm Release assets are exactly `store-catalog.toml` +
   `store-catalog.toml.minisig` (plus optional `catalog.json`).

Details: [docs/catalog-signing.md](docs/catalog-signing.md) ·
[docs/nova-consumption.md](docs/nova-consumption.md)

## Table of contents

| Category | Apps | Focus |
|----------|-----:|-------|
| [AI](#ai) | 36 | Terminal LLM clients, coding agents, and AI CLIs. |
| [Git](#git) | 31 | Git TUIs, diff tools, and VCS helpers. |
| [Dosya ve Arama](#files) | 72 | Finders, fuzzy selectors, file managers, and search. |
| [Geliştirme](#development) | 106 | HTTP clients, JSON tools, language CLIs, and developer utilities. |
| [Editörler](#editors) | 35 | Terminal editors and modal text editing tools. |
| [Sistem](#system) | 53 | Process monitors, disk tools, and host observability. |
| [Paneller](#panels) | 22 | Dashboards and system overview panels. |
| [Ağ](#networking) | 72 | DNS, bandwidth, traceroute, and network diagnostics. |
| [Konteyner](#containers) | 52 | Docker, Kubernetes, and container inspection tools. |
| [Veritabanı](#database) | 44 | Database CLIs, TUI clients, and query helpers. |
| [Güvenlik](#security) | 53 | Crypto, secrets, scanners, and signing tooling. |
| [Medya](#media) | 53 | Audio, video, and image terminal tools. |
| [Mesajlaşma](#messaging) | 33 | IRC, Matrix, and chat terminal clients. |
| [Verimlilik](#productivity) | 48 | Terminal multiplexers, notes, backup, and workflow helpers. |
| [Oyunlar](#games) | 35 | Terminal games and playful diversions. |
| [Ekran Koruyucular](#screensavers) | 20 | ASCII / terminal screensaver animations. |
| [Web](#web) | 28 | Text-mode browsers and web fetch helpers. |
| [Günlük](#daily) | 84 | Everyday utilities and general-purpose CLIs. |
| [Bulut ve Altyapı](#cloud) | 37 | Cloud provider CLIs, infrastructure as code, GitOps, and load testing. |
| [Kabuk ve İstem](#shells) | 28 | Shells, prompts, completions, and terminal session launchers. |
| [Paket ve Sürüm](#packages) | 29 | Package manager helpers, language runtimes, and version managers. |

## Trust classes

| Class | Meaning |
|-------|---------|
| **A** | Distro / official package manager (`apt`/`dnf`/`pacman`/`brew`) |
| **B** | Project official binary (`download_archive`, signature preferred) |
| **C** | Registry (`cargo`/`npm`/`pipx`/`uv`) — requires `risk_note` |
| **D** | Manual docs only |

Arch hosts: prefer `pacman` when the package exists in official repos.

## Catalog

<a id="ai"></a>

### AI

Terminal LLM clients, coding agents, and AI CLIs.

| App | Description | Trust | Install |
|-----|-------------|:-----:|---------|
| [agent-deck](https://github.com/asheshgoplani/agent-deck) | Yapay zekâ kodlama ajanlarının oturumlarını tek ekranda yönetir. | A | `brew` |
| [aichat](https://github.com/sigoden/aichat) | Çok modellı AI CLI sohbet aracı. | C | `cargo` |
| [Aider](https://aider.chat) | Terminalde LLM ile çift programlama; Claude ve GPT ile kod düzenler. | C | `pipx` |
| [Amp](https://ampcode.com) | Sourcegraph'in terminal odaklı AI kodlama ajanı. | C | `npm` |
| [Auggie](https://www.augmentcode.com/) | Augment Code terminal asistanı. | C | `npm` |
| [chatgpt-cli](https://github.com/kardolus/chatgpt-cli) | Basit ChatGPT komut satırı istemcisi. | D | `manual` |
| [Claude Code](https://code.claude.com) | Anthropic'in terminal tabanlı kodlama asistanı. | C | `npm` |
| [Claude Code Usage Monitor](https://github.com/Maciek-roboblog/Claude-Code-Usage-Monitor) | Claude Code kullanımını ve kalan kotayı canlı izler. | C | `pipx` |
| [Codex](https://github.com/openai/codex) | OpenAI'nin terminal tabanlı kodlama ajanı. | C | `npm` |
| [Continue CLI](https://continue.dev) | Continue.dev açık kaynak kod asistanının CLI istemcisi. | C | `npm` |
| [Crush](https://github.com/charmbracelet/crush) | Charmbracelet'in terminal AI kodlama ajanı. | A | `brew` |
| [Elia](https://github.com/darrenburns/elia) | Klavye odaklı terminal LLM sohbet uygulaması. | C | `pipx` |
| [Fabric](https://github.com/danielmiessler/fabric) | AI örüntüleri ile içerik işleme CLI. | A | `pacman` |
| [Gemini CLI](https://github.com/google-gemini/gemini-cli) | Google Gemini için resmi terminal kodlama istemcisi. | C | `npm` |
| [GitHub Copilot CLI](https://github.com/github/copilot-cli) | GitHub Copilot'un terminal kodlama ajanı. | C | `npm` |
| [Goose](https://block.github.io/goose/) | Block'un açık kaynaklı, yerel çalışabilen AI ajanı. | D | `manual` |
| [gptme](https://github.com/gptme/gptme) | Terminalde kod çalıştırabilen kişisel AI asistanı. | C | `pipx` |
| [llama.cpp](https://github.com/ggml-org/llama.cpp) | Yerel LLM modellerini CPU/GPU üzerinde çalıştırır (llama-cli). | A | `brew` |
| [llm](https://llm.datasette.io) | Simon Willison'ın çok modellli komut satırı LLM aracı. | C | `pipx` |
| [llmfit](https://github.com/AlexsJones/llmfit) | Donanıma göre hangi yerel LLM modellerinin çalışacağını önerir (TUI). | A | `pacman` |
| [mods](https://github.com/charmbracelet/mods) | CLI için AI (Charmbracelet). | A | `brew` |
| [oh-my-pi](https://github.com/can1357/oh-my-pi) | omp (oh-my-pi), Stencil Labs’ın Pi tabanlı terminal kodlama ajanıdır: 60+ model sağlayıcısı, 31+ yerleşik araç, LSP ve gerçek hata ayıklayıcı (DAP) desteği sunar. Dosya okuma/düzenleme, alt ajanlar, kod çalıştırma ve işbirliği oturumları içerir. Nova bir mağaza/başlatıcıdır; oh-my-pi projede kod yazıp düzenleyen ajanın kendisidir. | D | `manual` |
| [Ollama](https://ollama.com/) | Yerel LLM çalıştırma ve yönetme. | A | `pacman` |
| [OpenCode](https://opencode.ai) | Terminalde çalışan açık kaynaklı yapay zekâ kodlama asistanı. | C | `npm` |
| [OpenHands](https://github.com/All-Hands-AI/OpenHands) | Açık kaynak AI yazılım mühendisi ajanı. | C | `pipx` |
| [oterm](https://github.com/ggozad/oterm) | Ollama modelleriyle sohbet için terminal arayüzü. | A | `brew` |
| [Piper](https://github.com/OHF-Voice/piper1-gpl) | Hızlı, yerel metinden sese dönüştürücü. | C | `pipx` |
| [Plandex](https://github.com/plandex-ai/plandex) | Büyük kod tabanları için terminal AI geliştirme aracı. | D | `manual` |
| [Qwen Code](https://github.com/QwenLM/qwen-code) | Alibaba Qwen modelleri için terminal kodlama istemcisi. | C | `npm` |
| [RamaLama](https://github.com/containers/ramalama) | Yerel AI modellerini konteyner içinde çalıştırır. | A | `brew` |
| [repomix](https://github.com/yamadashy/repomix) | Bir kod deposunu yapay zekâya verilecek tek bir dosyada toplar. | C | `npm` |
| [ShellGPT](https://github.com/TheR1D/shell_gpt) | ChatGPT destekli kabuk asistanı (sgpt). | C | `pipx` |
| [tgpt](https://github.com/aandrew-me/tgpt) | ChatGPT benzeri terminal AI istemcisi. | A | `pacman` |
| [tts](https://github.com/coqui-ai/TTS) | Coqui TTS komut satırı ses sentezi. | C | `pipx` |
| [VT Code](https://github.com/vinhnx/vtcode) | Yerel öncelikli terminal AI kodlama ajanı (CLI). | A | `brew` |
| [whisper.cpp](https://github.com/ggml-org/whisper.cpp) | Sesi yerelde yazıya döken konuşma tanıma aracı. | D | `manual` |

<a id="git"></a>

### Git

Git TUIs, diff tools, and VCS helpers.

| App | Description | Trust | Install |
|-----|-------------|:-----:|---------|
| [delta](https://github.com/dandavison/delta) | Git diff'lerini renkli ve okunaklı gösterir; genellikle git yapılandırmasına bağlanır. | A | `apt` |
| [diff-so-fancy](https://github.com/so-fancy/diff-so-fancy) | Git diff çıktısını daha okunaklı ve renkli gösterir. | A | `brew` |
| [difftastic](https://difftastic.wilfred.me.uk/) | Sözdizimi bilen yapısal diff aracı (difft). | A | `pacman` |
| [ggc](https://github.com/bmf-san/ggc) | Geleneksel komutlar ve TUI sunan modern Git CLI. | A | `brew` |
| [gh-dash](https://github.com/dlvhdr/gh-dash) | GitHub PR ve issue'ları için zengin terminal panosu. | D | `manual` |
| [Git Town](https://github.com/git-town/git-town) | Git Town, özellik dallarının oluşturma, senkron, PR önerme, birleştirme ve temizleme adımlarını otomatikleştiren Git komut setidir. Git Flow, GitHub/GitLab Flow ve trunk-based iş akışlarıyla uyumludur; mono-repo ve yığılmış (stacked) değişiklikleri destekler. hack/sync/propose/ship ile çakışma sonrası continue/undo sunar. Nova depo yaşam döngüsü yönetmez; Git Town dal iş akışını hızlandırır. | A | `pacman` |
| [git-absorb](https://github.com/tummychow/git-absorb) | Otomatik fixup commit emici. | A | `pacman` |
| [git-cliff](https://github.com/orhun/git-cliff) | Changelog üretici. | A | `pacman` |
| [git-crypt](https://www.agwa.name/projects/git-crypt/) | Depodaki seçili dosyaları şeffaf biçimde şifreler. | A | `pacman` |
| [git-extras](https://github.com/tj/git-extras) | git için 60'tan fazla yardımcı alt komut. | A | `apt` |
| [git-filter-repo](https://github.com/newren/git-filter-repo) | Git geçmişini hızlı ve güvenle yeniden yazar. | A | `pacman` |
| [git-lfs](https://git-lfs.com/) | Git Large File Storage. | A | `pacman` |
| [git-quick-stats](https://github.com/arzzen/git-quick-stats) | Depo için hızlı katkı ve commit istatistikleri. | A | `apt` |
| [git-secret](https://github.com/sobolevn/git-secret) | Gizli dosyaları git deposunda şifreli saklar. | A | `brew` |
| [gita](https://github.com/nosarthur/gita) | Birden çok git deposunu tek yerden yönetir. | A | `brew` |
| [GitHub CLI](https://cli.github.com/) | GitHub için resmi komut satırı aracı (PR, issue, Actions). | A | `apt` |
| [gitmoji-cli](https://github.com/carloscuesta/gitmoji-cli) | Commit mesajlarına etkileşimli olarak gitmoji ekler. | C | `npm` |
| [gitoxide](https://github.com/Byron/gitoxide) | Rust ile yazılmış hızlı Git uygulaması (gix). | A | `pacman` |
| [gitsign](https://github.com/sigstore/gitsign) | Commit'leri Sigstore ile anahtarsız imzalar. | A | `brew` |
| [gitu](https://github.com/altsem/gitu) | Magit esinli TUI Git istemcisi. | A | `pacman` |
| [gitui](https://github.com/gitui-org/gitui) | Rust ile yazılmış hızlı Git terminal arayüzü. | A | `pacman` |
| [glab](https://gitlab.com/gitlab-org/cli) | GitLab resmi CLI. | A | `pacman` |
| [jj](https://github.com/jj-vcs/jj) | Jujutsu: Git uyumlu, basit ve güçlü sürüm kontrol sistemi. | A | `pacman` |
| [lazygit](https://github.com/jesseduffield/lazygit) | Git işlemleri için klavye odaklı terminal arayüzü. | B | `download_archive` |
| [Mergiraf](https://mergiraf.org/) | Söz dizimini anlayarak git çakışmalarını çözer. | A | `pacman` |
| [onefetch](https://github.com/o2sh/onefetch) | Git deposu özetini terminalde gösteren araç. | A | `pacman` |
| [serie](https://github.com/lusingander/serie) | Zengin git commit grafiği gösteren terminal aracı. | A | `pacman` |
| [soft-serve](https://github.com/charmbracelet/soft-serve) | Komut satırı için self-host Git sunucusu (Charm). | D | `manual` |
| [tea](https://gitea.com/gitea/tea) | Gitea CLI. | D | `manual` |
| [tig](https://jonas.github.io/tig/) | ncurses tabanlı metin kipinde Git arayüzü. | A | `apt` |
| [wrkflw](https://github.com/bahdotsh/wrkflw) | GitHub Actions iş akışlarını yerelde doğrular ve çalıştırır. | A | `brew` |

<a id="files"></a>

### Dosya ve Arama

Finders, fuzzy selectors, file managers, and search.

| App | Description | Trust | Install |
|-----|-------------|:-----:|---------|
| [7-Zip](https://www.7-zip.org/) | 7z ve birçok arşiv biçimini sıkıştırır ve açar. | A | `pacman` |
| [atool](https://www.nongnu.org/atool/) | Her türlü arşivi tek komutla açar ve oluşturur. | A | `pacman` |
| [autorestic](https://github.com/cupcakearmy/autorestic) | restic yedeklerini ayar dosyasıyla kolayca yönetir. | A | `brew` |
| [bat](https://github.com/sharkdp/bat) | Sözdizimi renklendirmeli dosya görüntüleyici. | A | `apt` |
| [bfs](https://github.com/tavianator/bfs) | find komutunun genişlik öncelikli, hızlı bir benzeri. | A | `brew` |
| [broot](https://github.com/Canop/broot) | Dizin ağacını etkileşimli gezen dosya gezgini. | C | `cargo` |
| [bup](https://github.com/bup/bup) | Git paket biçimini kullanan verimli yedekleme sistemi. | A | `brew` |
| [clifm](https://github.com/leo-arch/clifm) | Komut satırı dosya yöneticisi. | D | `manual` |
| [colorls](https://github.com/athityakumar/colorls) | ls çıktısını renk ve simgelerle süsler. | D | `manual` |
| [doxx](https://github.com/bgreenwell/doxx) | Word (.docx) belgelerini terminalde görüntüler. | A | `brew` |
| [dust](https://github.com/bootandy/dust) | Disk kullanımını ağaç olarak gösteren du alternatifi. | C | `cargo` |
| [dysk](https://dystroy.org/dysk/) | Bağlı diskleri ve doluluklarını tabloda gösterir. | A | `brew` |
| [eza](https://github.com/eza-community/eza) | Renkli ve simgeli dizin listesi; `ls`ye modern alternatif. | B | `download_archive` |
| [F2](https://f2.freshman.tech/) | Toplu dosya yeniden adlandırma, önizlemeli ve geri alınabilir. | A | `brew` |
| [far2l](https://github.com/elfmz/far2l) | Far Manager Linux portu. | D | `manual` |
| [fclones](https://github.com/pkolaczk/fclones) | Yinelenen dosyaları hızla bulur ve temizler. | A | `brew` |
| [fd](https://github.com/sharkdp/fd) | Kullanıcı dostu, hızlı dosya bulucu; find alternatifi. | A | `apt` |
| [fdupes](https://github.com/adrianlopezroche/fdupes) | Yinelenen dosya bulucu. | A | `pacman` |
| [felix](https://github.com/kyoheiu/felix) | Vim tuş bağlamalı TUI dosya yöneticisi. | A | `pacman` |
| [fff](https://github.com/dylanaraps/fff) | Basit ve hızlı dosya yöneticisi. | D | `manual` |
| [fselect](https://github.com/jhspetersson/fselect) | Dosyaları SQL benzeri sorgularla bulur. | A | `brew` |
| [fzf](https://github.com/junegunn/fzf) | Bulanık arama aracı; tek başına çalışır, Ctrl+T/Ctrl+R/Alt+C kısayolları için kabuk entegrasyonu gerekir. | B | `download_archive` |
| [fzy](https://github.com/jhawthorn/fzy) | Hızlı bulanık bulucu. | A | `pacman` |
| [gdu](https://github.com/dundee/gdu) | Hızlı disk kullanım analizcisi (ncdu benzeri). | A | `brew` |
| [goful](https://github.com/anmitsu/goful) | Go ile yazılmış TUI dosya yöneticisi. | D | `manual` |
| [gtrash](https://github.com/umlx5h/gtrash) | rm alternatifli özellikli çöp kutusu CLI yöneticisi. | A | `brew` |
| [hunter](https://github.com/rabite0/hunter) | Rust ile yazılmış hızlı dosya yöneticisi. | C | `cargo` |
| [igrep](https://github.com/konradsz/igrep) | Etkileşimli grep / arama TUI'si. | A | `pacman` |
| [jless](https://github.com/PaulJuliusMartinez/jless) | JSON için etkileşimli komut satırı sayfalayıcı. | A | `pacman` |
| [joshuto](https://github.com/kamiyaa/joshuto) | Ranger esinli Rust terminal dosya yöneticisi. | A | `brew` |
| [lf](https://github.com/gokcehan/lf) | Go ile yazılmış terminal dosya yöneticisi. | A | `brew` |
| [lfrun](https://github.com/cirala/lfimg) | lf için görüntü önizleme sarmalayıcısı. | D | `manual` |
| [lsd](https://github.com/lsd-rs/lsd) | Renkli ikonlu modern ls alternatifi. | A | `pacman` |
| [lsix](https://github.com/hackerb9/lsix) | Resimleri terminalde küçük resim olarak listeler. | A | `brew` |
| [markitdown](https://github.com/microsoft/markitdown) | PDF, Word, Excel ve PowerPoint gibi belgeleri Markdown'a dönüştürür. | C | `pipx` |
| [massren](https://github.com/laurent22/massren) | Çok sayıda dosyayı metin düzenleyicinde yeniden adlandırır. | A | `brew` |
| [Midnight Commander](https://midnight-commander.org/) | Klasik iki panelli terminal dosya yöneticisi. | A | `apt` |
| [mmv](https://github.com/itchyny/mmv) | Dosyaları editörde düzenleyerek toplu yeniden adlandırır. | D | `manual` |
| [ncdu](https://dev.yorhel.nl/ncdu) | ncurses disk kullanım analizcisi. | A | `apt` |
| [nnn](https://github.com/jarun/nnn) | Hafif ve hızlı terminal dosya yöneticisi. | A | `apt` |
| [ouch](https://github.com/ouch-org/ouch) | Arşiv sıkıştırma / açma için kullanıcı dostu CLI. | A | `pacman` |
| [ov](https://github.com/noborus/ov) | Özellikli terminal metin görüntüleyici ve sayfalayıcı. | A | `brew` |
| [peco](https://github.com/peco/peco) | Etkileşimli süzgeç aracı. | A | `pacman` |
| [plakar](https://github.com/PlakarKorp/plakar) | Şifreli ve tekilleştirilmiş yedekleme aracı. | A | `brew` |
| [ranger](https://github.com/ranger/ranger) | Vim tuşlarıyla çalışan Python dosya yöneticisi. | A | `apt` |
| [rclone](https://rclone.org/) | Bulut depolama için rsync benzeri senkronizasyon. | A | `pacman` |
| [rdfind](https://github.com/pauldreik/rdfind) | Yedek/yinelenen dosya bulucu. | A | `pacman` |
| [recoverpy](https://github.com/PabloLec/RecoverPy) | Silinmiş veya üzerine yazılmış dosyaları etkileşimli olarak kurtarır. | A | `brew` |
| [repgrep](https://github.com/acheronfail/repgrep) | ripgrep için etkileşimli bul-ve-değiştir aracı. | A | `pacman` |
| [rich-cli](https://github.com/Textualize/rich-cli) | Markdown, JSON, CSV ve kodu terminalde renkli gösterir. | C | `pipx` |
| [ripgrep (rg)](https://github.com/BurntSushi/ripgrep) | Çok hızlı dosya içeriği arama aracı. | B | `download_archive` |
| [ripgrep-all](https://github.com/phiresky/ripgrep-all) | ripgrep'i PDF, e-kitap, Office belgesi ve arşivlerin içinde de arattırır. | A | `brew` |
| [rmlint](https://github.com/sahib/rmlint) | Yinelenen dosya bulucu ve temizleyici. | A | `apt` |
| [rsnapshot](https://github.com/rsnapshot/rsnapshot) | rsync ile anlık görüntü tarzında yedek alır. | A | `brew` |
| [sad](https://github.com/ms-jpq/sad) | Dosyalarda önizlemeli bul ve değiştir yapar. | A | `brew` |
| [shallow-backup](https://github.com/alichtman/shallow-backup) | Ayar dosyalarını ve paket listelerini git ile yedekler. | A | `brew` |
| [sift](https://github.com/svent/sift) | grep'e hızlı ve güçlü bir alternatif. | A | `brew` |
| [skim](https://github.com/skim-rs/skim) | Rust bulanık bulucu (fzf alternatifi). | A | `pacman` |
| [sshfs](https://github.com/libfuse/sshfs) | Uzak bir sunucudaki klasörü SSH ile yerel klasör gibi bağlar. | A | `brew` |
| [stu](https://github.com/lusingander/stu) | Amazon S3 tarayıcı TUI'si. | A | `brew` |
| [superfile](https://github.com/yorukot/superfile) | Modern ve güzel terminal dosya yöneticisi. | A | `brew` |
| [television](https://github.com/alexpasmantier/television) | Genel amaçlı, hızlı terminal bulanık (fuzzy) bulucu. | A | `pacman` |
| [tere](https://github.com/mgunyho/tere) | Klasörler arasında hızla gezinip cd yapmayı kolaylaştırır. | A | `brew` |
| [termscp](https://github.com/veeso/termscp) | SCP/SFTP/FTP/S3/SMB için özellik zengin terminal dosya transfer TUI'si. | A | `pacman` |
| [trash-cli](https://github.com/andreafrancia/trash-cli) | Dosyaları silmek yerine çöp kutusuna taşır. | A | `pacman` |
| [ugrep](https://ugrep.com/) | grep uyumlu, TUI arama ekranı da olan hızlı arama aracı. | A | `pacman` |
| [Vifm](https://vifm.info/) | vim benzeri dosya yöneticisi. | A | `pacman` |
| [vivid](https://github.com/sharkdp/vivid) | Temalı LS_COLORS renk ayarları üretir. | A | `brew` |
| [walk](https://github.com/antonmedv/walk) | Klasörler arasında hızla gezinen terminal dosya yöneticisi. | A | `brew` |
| [xplr](https://github.com/sayanarijit/xplr) | Hacklenebilir, minimal dosya gezgini. | A | `pacman` |
| [yazi](https://github.com/sxyazi/yazi) | Rust ile yazılmış hızlı terminal dosya yöneticisi. | C | `cargo` |
| [zip](https://infozip.sourceforge.net/Zip.html) | ZIP arşivleri oluşturur. | A | `pacman` |

<a id="development"></a>

### Geliştirme

HTTP clients, JSON tools, language CLIs, and developer utilities.

| App | Description | Trust | Install |
|-----|-------------|:-----:|---------|
| [act](https://github.com/nektos/act) | GitHub Actions iş akışlarını yerelde çalıştırır. | A | `brew` |
| [actionlint](https://github.com/rhysd/actionlint) | GitHub Actions workflow dosyaları için statik denetleyici. | A | `pacman` |
| [air](https://github.com/air-verse/air) | Go projelerinde dosya değişince uygulamayı otomatik yeniden başlatır. | D | `manual` |
| [ast-grep](https://ast-grep.github.io/) | AST tabanlı yapısal kod arama, lint ve yeniden yazma (sg). | A | `pacman` |
| [ATAC](https://github.com/Julien-cpsn/ATAC) | Hesapsız, çevrimdışı TUI API istemcisi (Postman alternatifi). | C | `cargo` |
| [bacon](https://dystroy.org/bacon/) | Rust projelerini arka planda derleyip hataları canlı gösterir. | A | `pacman` |
| [Bash Language Server](https://github.com/bash-lsp/bash-language-server) | Bash betikleri için editör dil sunucusu (LSP). | A | `pacman` |
| [bats-core](https://github.com/bats-core/bats-core) | Bash betikleri için test çatısı. | A | `brew` |
| [bazel](https://bazel.build/) | Google Bazel derleme aracı. | A | `pacman` |
| [bench](https://github.com/gabriel439/bench) | Haskell benchmark aracı. | D | `manual` |
| [Biome](https://biomejs.dev/) | JavaScript/TypeScript için hızlı biçimlendirici ve linter. | A | `brew` |
| [black](https://github.com/psf/black) | Kararsız Python biçimlendirici. | A | `pacman` |
| [Blink](https://github.com/jart/blink) | Küçük ve hızlı bir x86-64 Linux öykünücüsü. | A | `brew` |
| [bpftrace](https://bpftrace.org/) | eBPF ile çekirdek ve uygulama izleme dili. | A | `pacman` |
| [cargo-audit](https://rustsec.org/) | Rust bağımlılıklarındaki güvenlik açıklarını denetler. | A | `pacman` |
| [cargo-edit](https://github.com/killercup/cargo-edit) | Cargo.toml bağımlılıklarını komutla ekler ve yükseltir. | A | `pacman` |
| [cargo-nextest](https://nexte.st/) | Rust testlerini daha hızlı ve okunaklı çalıştırır. | A | `pacman` |
| [cargo-watch](https://github.com/watchexec/cargo-watch) | Dosya değişince cargo komutlarını yeniden çalıştırır. | A | `pacman` |
| [ccache](https://ccache.dev/) | Derleyici önbelleği. | A | `pacman` |
| [cgdb](https://github.com/cgdb/cgdb) | GNU Debugger için curses tabanlı TUI ön yüz. | A | `pacman` |
| [clang-format](https://clang.llvm.org/docs/ClangFormat.html) | C/C++/Java/JS kodunu biçimlendirir. | A | `pacman` |
| [clangd](https://clangd.llvm.org/) | C/C++ dil sunucusu. | A | `pacman` |
| [cloc](https://github.com/AlDanial/cloc) | Kod satırı sayacı. | A | `pacman` |
| [cmake](https://cmake.org/) | Çapraz platform derleme sistemi. | A | `pacman` |
| [codespell](https://github.com/codespell-project/codespell) | Kod ve belgelerdeki yaygın yazım hatalarını düzeltir. | A | `pacman` |
| [cookiecutter](https://github.com/cookiecutter/cookiecutter) | Hazır şablonlardan yeni proje iskeleti oluşturur. | A | `brew` |
| [cscope](https://cscope.sourceforge.net/) | C kaynak kodu tarayıcı ve çapraz referans aracı. | A | `pacman` |
| [Delve](https://github.com/go-delve/delve) | Go programları için hata ayıklayıcı (dlv). | A | `pacman` |
| [desed](https://github.com/SoptikHa2/desed) | sed betikleri için etkileşimli hata ayıklama TUI'si. | A | `brew` |
| [direnv](https://direnv.net/) | Dizine özel ortam değişkenlerini otomatik yükler. | A | `apt` |
| [dprint](https://dprint.dev/) | Birçok dil için eklentili kod biçimlendirici. | A | `brew` |
| [dyff](https://github.com/homeport/dyff) | YAML dosyaları arasındaki farkları anlamlı biçimde gösterir. | A | `brew` |
| [ec](https://github.com/editorconfig-checker/editorconfig-checker) | EditorConfig doğrulayıcı. | A | `pacman` |
| [eslint](https://eslint.org/) | JavaScript/TypeScript linter. | C | `npm` |
| [euporie](https://github.com/joouha/euporie) | Terminalde Jupyter notebook istemcisi. | C | `pipx` |
| [fastmod](https://github.com/facebookincubator/fastmod) | Kod tabanında etkileşimli toplu bul ve değiştir yapar. | A | `brew` |
| [flamegraph](https://github.com/brendangregg/FlameGraph) | Flame graph betikleri. | D | `manual` |
| [fx](https://github.com/antonmedv/fx) | Etkileşimli terminal JSON görüntüleyici ve işleyici. | C | `npm` |
| [gdb](https://www.gnu.org/software/gdb/) | GNU hata ayıklayıcı. | A | `pacman` |
| [golangci-lint](https://golangci-lint.run/) | Go için hızlı, çok kurallı lint çalıştırıcısı. | A | `pacman` |
| [gopls](https://github.com/golang/tools) | Go dil sunucusu. | A | `pacman` |
| [grex](https://github.com/pemistahl/grex) | Verdiğin örnek metinlerden düzenli ifade (regex) üretir. | A | `brew` |
| [grpcurl](https://github.com/fullstorydev/grpcurl) | gRPC sunucularıyla curl benzeri konuşma aracı. | A | `brew` |
| [heaptrack](https://github.com/KDE/heaptrack) | Yığın bellek profilleyicisi. | A | `pacman` |
| [hexyl](https://github.com/sharkdp/hexyl) | Renkli hex görüntüleyici. | A | `pacman` |
| [HTTPie](https://httpie.io/) | İnsan dostu HTTP istemcisi. | A | `apt` |
| [Hurl](https://hurl.dev/) | Düz metin dosyalarıyla HTTP istekleri çalıştırır ve test eder. | A | `pacman` |
| [hyperfine](https://github.com/sharkdp/hyperfine) | Komut satırı kıyaslama aracı. | A | `apt` |
| [jqp](https://github.com/noahgorstein/jqp) | jq ifadelerini denemek için TUI oyun alanı. | A | `brew` |
| [just](https://github.com/casey/just) | Komut çalıştırıcı; Makefile'a modern alternatif. | A | `apt` |
| [kaskade](https://github.com/sauljabin/kaskade) | Apache Kafka için metin kullanıcı arayüzü. | A | `brew` |
| [lldb](https://lldb.llvm.org/) | LLVM hata ayıklayıcı. | A | `pacman` |
| [loc](https://github.com/cgag/loc) | Hızlı satır sayacı (Rust). | C | `cargo` |
| [logdy](https://github.com/logdyhq/logdy-core) | Günlükleri canlı olarak web arayüzünde izler. | A | `brew` |
| [ltrace](https://www.ltrace.org/) | Kütüphane çağrısı izleyici. | A | `pacman` |
| [Lua Language Server](https://luals.github.io/) | Lua için editör dil sunucusu (LSP). | A | `pacman` |
| [markdownlint-cli2](https://github.com/DavidAnson/markdownlint-cli2) | Markdown dosyalarını kurallara göre denetler. | A | `brew` |
| [Marksman](https://github.com/artempyanykh/marksman) | Markdown için editör dil sunucusu (LSP). | A | `brew` |
| [meson](https://mesonbuild.com/) | Hızlı ve kullanıcı dostu derleme sistemi. | A | `pacman` |
| [mise](https://mise.jdx.dev/) | Çoklu dil sürüm yöneticisi (asdf alternatifi). | A | `brew` |
| [mitmproxy](https://www.mitmproxy.org) | Etkileşimli HTTPS ara sunucusu ve trafik inceleme aracı. | A | `apt` |
| [mold](https://github.com/rui314/mold) | Modern hızlı bağlayıcı (linker). | A | `pacman` |
| [mypy](https://mypy-lang.org/) | Python statik tür denetleyici. | A | `pacman` |
| [nap](https://github.com/maaslalani/nap) | Terminal kod parçacığı (snippet) yöneticisi. | A | `brew` |
| [ninja](https://ninja-build.org/) | Küçük ve hızlı derleme sistemi. | A | `pacman` |
| [openapi-tui](https://github.com/zaghaghi/openapi-tui) | OpenAPI tanımlarını listeleyip tarayan ve çalıştıran TUI. | A | `pacman` |
| [perf](https://perf.wiki.kernel.org/) | Linux performans sayaçları. | A | `pacman` |
| [pm2](https://github.com/Unitech/pm2) | Node.js uygulamalarını arka planda çalıştırır, yeniden başlatır ve izler. | C | `npm` |
| [posting](https://github.com/darrenburns/posting) | Terminalde yaşayan güçlü HTTP istemcisi. | C | `pipx` |
| [pre-commit](https://pre-commit.com/) | Git kanca yöneticisi. | A | `pacman` |
| [presenterm](https://github.com/mfontanini/presenterm) | Markdown sunumlarını terminalde gösteren araç. | A | `pacman` |
| [prettier](https://prettier.io/) | Kod biçimlendirici. | C | `npm` |
| [pudb](https://github.com/inducer/pudb) | Tam ekran konsol tabanlı Python hata ayıklayıcı. | A | `pacman` |
| [pyright](https://github.com/microsoft/pyright) | Microsoft Python dil sunucusu CLI. | C | `npm` |
| [reflex](https://github.com/cespare/reflex) | Dosyalar değişince istediğin komutu çalıştırır. | A | `brew` |
| [release-it](https://github.com/release-it/release-it) | Sürüm numarası, etiket ve paket yayınlamayı otomatikleştirir. | A | `brew` |
| [resterm](https://github.com/unkn0wn-root/resterm) | HTTP, GraphQL, gRPC ve WebSocket için terminal API istemcisi. | A | `brew` |
| [ruff](https://github.com/astral-sh/ruff) | Çok hızlı Python linter ve biçimlendirici. | C | `pipx` |
| [runme](https://github.com/stateful/runme) | Markdown runbook ve README içindeki komutları çalıştırır. | A | `brew` |
| [rust-analyzer](https://rust-analyzer.github.io/) | Rust dil sunucusu. | A | `pacman` |
| [scc](https://github.com/boyter/scc) | Hızlı kod satırı / karmaşıklık sayacı (Sloc Cloc and Code). | A | `brew` |
| [sccache](https://github.com/mozilla/sccache) | Paylaşımlı derleme önbelleği (Rust/C++). | A | `pacman` |
| [scooter](https://github.com/thomasschafer/scooter) | Etkileşimli bul ve değiştir TUI'si. | A | `brew` |
| [scriptisto](https://github.com/igor-petruk/scriptisto) | Derlenen dillerle de shebang betikleri yazmayı sağlar. | A | `brew` |
| [sequin](https://github.com/charmbracelet/sequin) | ANSI kaçış dizilerini okunabilir gösteren Charm aracı. | A | `brew` |
| [ShellCheck](https://www.shellcheck.net/) | Kabuk betiği statik analiz aracı. | A | `apt` |
| [shellspec](https://github.com/shellspec/shellspec) | Kabuk betikleri için BDD test çatısı. | A | `brew` |
| [shfmt](https://github.com/mvdan/sh) | Kabuk betik biçimlendirici. | A | `pacman` |
| [slumber](https://github.com/LucasPickering/slumber) | Terminal tabanlı REST / HTTP istemcisi. | A | `pacman` |
| [strace](https://strace.io/) | Sistem çağrısı izleyici. | A | `pacman` |
| [StyLua](https://github.com/JohnnyMorganz/StyLua) | Lua kodunu biçimlendirir. | A | `pacman` |
| [Taplo](https://taplo.tamasfe.dev/) | TOML dosyalarını biçimlendirir ve doğrular. | A | `pacman` |
| [tftui](https://github.com/idoavrah/terraform-tui) | Terraform plan/state için metin kullanıcı arayüzü. | C | `pipx` |
| [tokei](https://github.com/XAMPPRocky/tokei) | Kod satırı ve dil istatistikleri sayacı. | C | `cargo` |
| [tsc](https://www.typescriptlang.org/) | TypeScript derleyicisi. | A | `pacman` |
| [typos](https://github.com/crate-ci/typos) | Kaynak koddaki yazım hatalarını hızlıca bulur. | A | `pacman` |
| [uv](https://github.com/astral-sh/uv) | Astral'ın çok hızlı Python paket ve proje yöneticisi. | A | `brew` |
| [Vale](https://vale.sh/) | Yazı stil rehberine göre metin denetleyicisi. | A | `brew` |
| [valgrind](https://valgrind.org/) | Bellek hata dedektörü. | A | `pacman` |
| [watchexec](https://github.com/watchexec/watchexec) | Dosya değişikliklerinde komut çalıştıran izleyici. | C | `cargo` |
| [websocat](https://github.com/vi/websocat) | WebSocket bağlantıları için netcat benzeri araç. | A | `brew` |
| [xh](https://github.com/ducaale/xh) | Rust ile yazılmış hızlı HTTPie dostu HTTP istemcisi. | C | `cargo` |
| [yamllint](https://github.com/adrienverge/yamllint) | YAML dosyalarındaki söz dizimi ve stil hatalarını bulur. | A | `pacman` |
| [yapf](https://github.com/google/yapf) | Python biçimlendirici. | C | `pipx` |
| [yo](https://github.com/yeoman/yo) | Yeoman şablonlarıyla yeni proje oluşturur. | A | `brew` |
| [yozefu](https://github.com/MAIF/yozefu) | Kafka kümelerindeki veriyi keşfetmek için TUI. | A | `brew` |

<a id="editors"></a>

### Editörler

Terminal editors and modal text editing tools.

| App | Description | Trust | Install |
|-----|-------------|:-----:|---------|
| [amp](https://github.com/jmacdonald/amp) | Tam özellikli terminal metin editörü. | C | `cargo` |
| [bob](https://github.com/MordechaiHadad/bob) | Neovim sürümlerini kurar ve aralarında geçiş yapar. | A | `brew` |
| [dhex](https://www.dettus.net/dhex/) | Ncurses hex editörü. | A | `pacman` |
| [doctoc](https://github.com/thlorenz/doctoc) | Markdown dosyalarına otomatik içindekiler tablosu ekler. | C | `npm` |
| [dte](https://craigbarnes.gitlab.io/dte/) | Küçük ve kolay yapılandırılan terminal editörü. | A | `apt` |
| [durdraw](https://github.com/cmang/durdraw) | ASCII/ANSI sanat çizimi için çok yönlü metin düzenleyici. | A | `brew` |
| [edi](https://www.enlightenment.org/) | Enlightenment tabanlı metin editörü (CLI odak). | D | `manual` |
| [Emacs](https://www.gnu.org/software/emacs/) | Genişletilebilir metin editörü ve uygulama ortamı. | A | `apt` |
| [flow-control](https://github.com/neurocyte/flow) | Programcılar için hızlı terminal metin düzenleyicisi. | A | `brew` |
| [Fresh](https://github.com/sinelaw/fresh) | Fare destekli, kolay öğrenilen modern terminal editörü. | C | `npm` |
| [Frogmouth](https://github.com/Textualize/frogmouth) | Terminal Markdown tarayıcı/okuyucu. | C | `pipx` |
| [Helix](https://helix-editor.com/) | Modal, seçim-öncelikli modern terminal editörü. | C | `cargo` |
| [hexedit](https://github.com/pixel/hexedit) | Basit hex/binary editörü. | A | `pacman` |
| [HTE](https://hte.sourceforge.net/) | Hex / metin editörü (hte). | D | `manual` |
| [JED](https://www.jedsoft.org/jed/) | Emacs ve WordStar kısayollu programcı editörü. | A | `apt` |
| [joe](https://joe-editor.sourceforge.io/) | Joe's Own Editor — kolay öğrenilir. | A | `pacman` |
| [Kakoune](https://kakoune.org/) | Seçim-öncelikli modal kod editörü. | A | `apt` |
| [kibi](https://github.com/ilai-deutel/kibi) | 1024 satırdan kısa, minimal Rust metin editörü. | C | `cargo` |
| [md-tui](https://github.com/henriklovhaug/md-tui) | Terminalde Markdown işleyici / görüntüleyici. | A | `pacman` |
| [mdbook](https://github.com/rust-lang/mdBook) | Markdown dosyalarından çevrimiçi kitap ve belge sitesi üretir. | A | `brew` |
| [micro](https://micro-editor.github.io/) | Sezgisel, modern terminal metin editörü. | A | `apt` |
| [Microsoft Edit](https://github.com/microsoft/edit) | Microsoft Edit (msedit) basit terminal metin düzenleyicisi. | A | `pacman` |
| [mq](https://github.com/harehare/mq) | Markdown belgelerini jq tarzında sorgular. | A | `brew` |
| [nano](https://www.nano-editor.org/) | Basit ve yaygın terminal editörü. | A | `pacman` |
| [ne](https://ne.di.unimi.it/) | Nice Editor — kullanıcı dostu metin editörü. | A | `apt` |
| [Neovim](https://neovim.io/) | Vim'in genişletilebilir modern çatalı. | A | `apt` |
| [orbiton](https://github.com/xyproto/orbiton) | Yapılandırılabilir terminal editörü (o). | A | `pacman` |
| [ox](https://github.com/curlpipe/ox) | Basit ve esnek terminal metin düzenleyicisi. | A | `brew` |
| [tilde](https://os.ghalkes.nl/tilde/) | Sezgisel terminal metin editörü. | A | `apt` |
| [treemd](https://github.com/Epistates/treemd) | Ağaç tabanlı yapısal Markdown gezgini. | A | `pacman` |
| [Vim](https://www.vim.org/) | Klasik gelişmiş metin editörü. | A | `apt` |
| [vis](https://github.com/martanne/vis) | vi benzeri yapılandırılabilir editör. | A | `pacman` |
| [write-good](https://github.com/btford/write-good) | İngilizce metinlerdeki zayıf ifadeleri işaretler. | A | `brew` |
| [zee](https://github.com/zee-editor/zee) | Rust ile yazılmış modern terminal metin düzenleyicisi. | D | `manual` |
| [Zile](https://www.gnu.org/software/zile/) | Hafif Emacs klonu. | A | `apt` |

<a id="system"></a>

### Sistem

Process monitors, disk tools, and host observability.

| App | Description | Trust | Install |
|-----|-------------|:-----:|---------|
| [acpi](https://sourceforge.net/projects/acpiclient/) | Pil/ACPI bilgi aracı. | A | `pacman` |
| [alsamixer](https://www.alsa-project.org/) | ALSA ses karıştırıcı. | A | `pacman` |
| [amdgpu_top](https://github.com/Umio-Yasuno/amdgpu_top) | AMD GPU kullanımını ve süreçlerini gösterir. | A | `pacman` |
| [auto-cpufreq](https://github.com/AdnanHodzic/auto-cpufreq) | CPU hızını ve gücünü otomatik ayarlar. | D | `manual` |
| [bottom](https://github.com/ClementTsang/bottom) | Özelleştirilebilir grafik süreç/sistem monitörü (btm). | C | `cargo` |
| [bpftop](https://github.com/Netflix/bpftop) | Çalışan eBPF programlarının performansını izler. | D | `manual` |
| [brightnessctl](https://github.com/Hummer12007/brightnessctl) | Ekran parlaklığı kontrolü. | A | `pacman` |
| [btop](https://github.com/aristocratos/btop) | CPU, bellek, disk ve ağ kullanımını grafik olarak izler. | A | `apt` |
| [caligula](https://github.com/ifd3f/caligula) | Kullanıcı dostu hafif disk kalıbı yazma TUI'si. | A | `pacman` |
| [cpufetch](https://github.com/Dr-Noob/cpufetch) | İşlemci bilgisini logolu, güzel bir çıktıyla gösterir. | A | `pacman` |
| [cronboard](https://github.com/antoniorodr/cronboard) | Cron görevlerini terminal panelinden yönetir. | A | `brew` |
| [diskus](https://github.com/sharkdp/diskus) | du -sh'ye hızlı ve sade bir alternatif. | A | `brew` |
| [dmidecode](https://www.nongnu.org/dmidecode/) | BIOS/anakart bilgilerini (DMI) okur. | A | `pacman` |
| [duf](https://github.com/muesli/duf) | Diskleri ve doluluk oranlarını tablo hâlinde gösterir. | B | `download_archive` |
| [fastfetch](https://github.com/fastfetch-cli/fastfetch) | Hızlı sistem bilgisi / neofetch tarzı özet. | A | `brew` |
| [fio](https://github.com/axboe/fio) | Disk giriş/çıkış performansını ölçer. | A | `pacman` |
| [Glances](https://github.com/nicolargo/glances) | Çok panelli sistem izleyici; top/htop alternatifi. | A | `apt` |
| [htop](https://htop.dev/) | Etkileşimli süreç izleyici; top alternatifi. | A | `apt` |
| [hwinfo](https://github.com/openSUSE/hwinfo) | Donanım bilgisini ayrıntılı olarak sorgular. | A | `pacman` |
| [hyfetch](https://github.com/hykilpikonna/hyfetch) | Renk temalı sistem bilgisi aracı (neofetch çatalı). | A | `pacman` |
| [intel_gpu_top](https://gitlab.freedesktop.org/drm/igt-gpu-tools) | Intel GPU kullanımını anlık gösterir. | A | `pacman` |
| [inxi](https://smxi.org/docs/inxi.htm) | Sistem bilgi özeti. | A | `pacman` |
| [isd](https://github.com/isd-project/isd) | systemd birimlerini yönetmek için etkileşimli TUI. | C | `pipx` |
| [killport](https://github.com/jkfran/killport) | Belirli bir portu kullanan süreci sonlandırır. | A | `brew` |
| [kmon](https://github.com/orhun/kmon) | Linux çekirdek yöneticisi ve etkinlik monitörü. | C | `cargo` |
| [lazyjournal](https://github.com/Lifailon/lazyjournal) | journalctl, dosya ve konteyner günlükleri için TUI. | A | `brew` |
| [lshw](https://ezix.org/project/wiki/HardwareLiSter) | Donanım bileşenlerinin ayrıntılı listesini verir. | A | `pacman` |
| [lsof](https://github.com/lsof-org/lsof) | Hangi sürecin hangi dosya ve portu açtığını listeler. | A | `pacman` |
| [macchina](https://github.com/Macchina-CLI/macchina) | Hızlı sistem bilgisi (Rust). | A | `pacman` |
| [mackup](https://github.com/lra/mackup) | Uygulama ayarlarını yedekler ve bilgisayarlar arasında eşitler. | A | `brew` |
| [ncpamixer](https://github.com/fulhax/ncpamixer) | ncurses PulseAudio karıştırıcı. | D | `manual` |
| [neofetch](https://github.com/dylanaraps/neofetch) | Sistem bilgisi ASCII logo ile. Artık geliştirilmiyor; yerine fastfetch önerilir. | A | `apt` |
| [nerdlog](https://github.com/dimonomid/nerdlog) | Zaman çizelgeli, uzak öncelikli çoklu host TUI log görüntüleyici. | A | `brew` |
| [nmon](https://nmon.sourceforge.io/) | Linux performans ve kaynak izleme aracı. | A | `pacman` |
| [nvitop](https://github.com/XuehaiPan/nvitop) | NVIDIA GPU süreçleri için etkileşimli izleyici. | C | `pipx` |
| [nvme-cli](https://github.com/linux-nvme/nvme-cli) | NVMe diskleri yönetir ve sağlık bilgisini gösterir. | A | `pacman` |
| [nvtop](https://github.com/Syllo/nvtop) | AMD, Intel ve NVIDIA GPU süreç monitörü. | A | `apt` |
| [paleofetch](https://github.com/ssleert/paleofetch) | C ile yazılmış hızlı neofetch. | D | `manual` |
| [pfetch](https://github.com/dylanaraps/pfetch) | Çok küçük ve hızlı sistem bilgisi betiği. | D | `manual` |
| [powertop](https://github.com/fenrus75/powertop) | Güç tüketimi analizcisi. | A | `pacman` |
| [procs](https://github.com/dalance/procs) | Modern, kullanıcı dostu ps alternatifi. | C | `cargo` |
| [pulsemixer](https://github.com/GeorgeFilipkin/pulsemixer) | PulseAudio/PipeWire TUI karıştırıcı. | A | `pacman` |
| [screenfetch](https://github.com/KittyKatt/screenFetch) | Sistem bilgisi görüntüleyici. | A | `pacman` |
| [sensors](https://hwmon.wiki.kernel.org/lm_sensors) | Donanım sensörleri. | A | `pacman` |
| [smartmontools](https://www.smartmontools.org/) | Disklerin S.M.A.R.T. sağlık bilgisini okur (smartctl). | A | `pacman` |
| [stress-ng](https://github.com/ColinIanKing/stress-ng) | CPU, bellek ve diskte yük testi yapar. | A | `pacman` |
| [sysdig](https://github.com/draios/sysdig) | Sistem ve konteyner keşif / sorun giderme aracı (csysdig TUI). | A | `pacman` |
| [systemctl-tui](https://github.com/rgwood/systemctl-tui) | systemctl-tui, systemd birimlerini ve günlüklerini yönetmek için hızlı ve sade bir TUI’dir: servis/zamanlayıcı durumu ve logları gezme, başlat/durdur, birim dosyası görüntüleme/düzenleme. --host user@host ile SSH üzerinden uzaktan yönetim (uzakta ek kurulum gerekmez). Nova servis yöneticisi değildir; systemctl-tui Lazygit tarzı bir systemd yüzeyidir. | A | `pacman` |
| [systemd-manager-tui](https://github.com/matheus-git/systemd-manager-tui) | systemd servislerini terminal arayüzünden yönetir. | C | `cargo` |
| [systeroid](https://github.com/orhun/systeroid) | sysctl ayarlarını terminal arayüzüyle inceler ve değiştirir. | C | `cargo` |
| [sysz](https://github.com/joehillen/sysz) | systemctl için fzf tabanlı TUI. | D | `manual` |
| [TLP](https://linrunner.de/tlp/) | Dizüstü bilgisayarlarda pil ömrünü uzatan güç yönetimi. | A | `pacman` |
| [zenith](https://github.com/bvaisvil/zenith) | Grafik metriklerle terminal sistem monitörü. | C | `cargo` |

<a id="panels"></a>

### Paneller

Dashboards and system overview panels.

| App | Description | Trust | Install |
|-----|-------------|:-----:|---------|
| [atop](https://www.atoptool.nl/) | Gelişmiş sistem/process izleyici. | A | `pacman` |
| [bashtop](https://github.com/aristocratos/bashtop) | Bash kaynak izleyici. Artık geliştirilmiyor; yerine btop önerilir. | A | `pacman` |
| [below](https://github.com/facebookincubator/below) | Facebook'un zaman yolculuklu kaynak izleyicisi. | D | `manual` |
| [bmon](https://github.com/tgraf/bmon) | Bant genişliği izleyici ve hız ölçer. | A | `pacman` |
| [bpytop](https://github.com/aristocratos/bpytop) | Python kaynak izleyici. | A | `pacman` |
| [cointop](https://github.com/cointop-sh/cointop) | Kripto para takip TUI. | D | `manual` |
| [GoAccess](https://goaccess.io/) | Gerçek zamanlı web günlük analizcisi. | A | `pacman` |
| [gonzo](https://github.com/control-theory/gonzo) | k9s esinli gerçek zamanlı log analiz TUI'si. | A | `brew` |
| [gotop](https://github.com/xxxserxxx/gotop) | Grafiksel sistem izleyici. | D | `manual` |
| [gtop](https://github.com/aksakalli/gtop) | Terminalde grafikli sistem izleme paneli. | A | `brew` |
| [hwatch](https://github.com/blacknon/hwatch) | Modern watch alternatifi (geçmiş/diff). | C | `cargo` |
| [iftop](https://www.ex-parrot.com/pdw/iftop/) | Ağ bant genişliği izleyici. | A | `pacman` |
| [iotop](https://github.com/Tomas-M/iotop) | I/O kullanım izleyici. | A | `pacman` |
| [nethogs](https://github.com/raboof/nethogs) | Süreç bazlı ağ kullanımı. | A | `pacman` |
| [otel-tui](https://github.com/ymtdzzz/otel-tui) | OpenTelemetry verisi için terminal görüntüleyici. | A | `brew` |
| [Planor](https://github.com/mrusme/planor) | Bulut kaynak panosu (AWS vb.). | D | `manual` |
| [process-compose](https://github.com/f1bonacc1/process-compose) | Süreç orkestrasyon TUI (docker-compose benzeri). | D | `manual` |
| [s-tui](https://github.com/amanusk/s-tui) | CPU sıcaklık/gerilim stres terminal UI. | C | `pipx` |
| [ticker](https://github.com/achannarasappa/ticker) | Hisse senedi, kripto ve türev fiyatlarını terminalde izler. | A | `brew` |
| [tiptop](https://github.com/nschloe/tiptop) | Modern kaynak izleyici. | C | `pipx` |
| [ttyplot](https://github.com/tenox7/ttyplot) | Gelen verilerden terminalde canlı grafik çizer. | A | `brew` |
| [viddy](https://github.com/sachaos/viddy) | Modern watch, tarihçe ve diff ile. | A | `brew` |

<a id="networking"></a>

### Ağ

DNS, bandwidth, traceroute, and network diagnostics.

| App | Description | Trust | Install |
|-----|-------------|:-----:|---------|
| [AdGuardian](https://github.com/lissy93/AdGuardian-Term) | AdGuard Home için gerçek zamanlı trafik izleme TUI (resmi olmayan). | C | `cargo` |
| [aria2](https://aria2.github.io/) | Çok protokolü destekleyen indirme yardımcısı. | A | `apt` |
| [arp-scan](https://github.com/royhills/arp-scan) | Yerel ağdaki cihazları ARP ile bulur. | A | `pacman` |
| [asn](https://github.com/nitefood/asn) | IP, ASN ve BGP bilgilerini sorgular. | A | `brew` |
| [bandwhich](https://github.com/imsnif/bandwhich) | Ağ bant genişliğini süreç ve bağlantı bazında gösterir. Yerel arayüzleri izlemek için ek izinler gerekebilir. | C | `cargo` |
| [bore](https://github.com/ekzhang/bore) | Yerel bir portu internete açan basit tünel aracı. | C | `cargo` |
| [cloudflare-speed-cli](https://github.com/kavehtehrani/cloudflare-speed-cli) | Cloudflare üzerinden internet hız testi yapar. | A | `brew` |
| [croc](https://github.com/schollz/croc) | Bilgisayarlar arası kolay ve güvenli dosya transferi. | A | `pacman` |
| [curl](https://curl.se/) | Veri transfer ve HTTP istek aracı. | A | `apt` |
| [curlie](https://github.com/rs/curlie) | curl gücü, HTTPie kullanım kolaylığı. | A | `pacman` |
| [dig](https://www.isc.org/bind/) | DNS sorgu aracı (bind). | A | `pacman` |
| [dog](https://github.com/ogham/dog) | Kullanıcı dostu DNS istemcisi; dig alternatifi. | C | `cargo` |
| [doggo](https://github.com/mr-karan/doggo) | İnsan dostu komut satırı DNS istemcisi. | A | `pacman` |
| [ffsend](https://github.com/timvisee/ffsend) | Dosyaları uçtan uca şifreli bağlantıyla paylaşır. | A | `brew` |
| [godap](https://github.com/Macmod/godap) | LDAP dizinlerini gezmek için terminal arayüzü. | A | `brew` |
| [gping](https://github.com/orf/gping) | Grafikli ping; birden fazla hostu görsel izler. | C | `cargo` |
| [httpstat](https://github.com/reorx/httpstat) | curl isteğinin aşamalarını zamanlarıyla gösterir. | A | `brew` |
| [ipcalc](https://jodies.de/ipcalc) | IP adresi ve alt ağ hesaplayıcı. | A | `pacman` |
| [iperf3](https://iperf.fr/) | Ağ performans ölçümü. | A | `pacman` |
| [iproute2 (ip, ss)](https://wiki.linuxfoundation.org/networking/iproute2) | Arayüz, yönlendirme ve soket bilgilerini gösterir. | A | `pacman` |
| [lazyssh](https://github.com/Adembc/lazyssh) | SSH sunucularını yöneten terminal arayüzü. | A | `brew` |
| [lftp](https://github.com/lavv17/lftp) | FTP, SFTP ve HTTP için gelişmiş dosya aktarım istemcisi. | A | `brew` |
| [Magic Wormhole](https://magic-wormhole.readthedocs.io/) | Kısa bir kodla iki bilgisayar arasında güvenli dosya aktarır. | A | `pacman` |
| [mosh](https://mosh.org/) | Kopmalara dayanıklı mobil kabuk (SSH alternatifi). | A | `pacman` |
| [mtr](https://github.com/traviscross/mtr) | ping ve traceroute'u birleştiren ağ tanılama aracı. Hedef adresi vermek gerekir. | A | `apt` |
| [ncat](https://nmap.org/ncat/) | Nmap netcat (ncat). | A | `pacman` |
| [netcat](https://man.openbsd.org/nc.1) | TCP/UDP İsviçre çakısı (OpenBSD netcat). | A | `pacman` |
| [ngrep](https://github.com/jpr5/ngrep) | Ağ paketlerinde grep benzeri arama. | A | `pacman` |
| [nload](https://github.com/rolandriegel/nload) | Ağ trafiğini anlık grafikle gösterir. | A | `pacman` |
| [nmap](https://nmap.org/) | Ağ keşif ve güvenlik tarama aracı. | A | `apt` |
| [nmcli (NetworkManager)](https://networkmanager.dev/) | Wi-Fi ve ağ bağlantılarını terminalden yönetir; nmtui içerir. | A | `pacman` |
| [oha](https://github.com/hatoo/oha) | HTTP yük üreteci (rakyll/hey esinli, TUI). | A | `pacman` |
| [oryx](https://github.com/pythops/oryx) | eBPF ile ağ trafiği dinleme TUI'si. | A | `pacman` |
| [proxelar](https://github.com/emanuele-em/proxelar) | HTTP trafiğini yerelde inceleyen ve değiştiren vekil sunucu. | A | `brew` |
| [q](https://github.com/natesales/q) | DoH, DoT ve DoQ destekli DNS sorgu aracı. | A | `brew` |
| [qrcp](https://github.com/claudiodangelis/qrcp) | QR kod ile bilgisayardan telefona Wi-Fi üzerinden dosya aktarır. | A | `brew` |
| [rtorrent](https://github.com/rakshasa/rtorrent) | Terminalde çalışan BitTorrent istemcisi. | A | `brew` |
| [rustnet](https://github.com/domcyrus/rustnet) | eBPF ve paket incelemesiyle gerçek zamanlı ağ izleme TUI'si. | A | `pacman` |
| [rustscan](https://github.com/RustScan/RustScan) | Hızlı modern port tarayıcı. | A | `pacman` |
| [sharing](https://github.com/parvardegr/sharing) | Dosya ve klasörleri QR kod ile ağdaki cihazlarla paylaşır. | C | `npm` |
| [shell2http](https://github.com/msoap/shell2http) | Kabuk komutlarını HTTP üzerinden çalıştıran küçük sunucu. | A | `brew` |
| [sngrep](https://github.com/irontec/sngrep) | SIP mesaj akışlarını terminalde gösterir. | A | `brew` |
| [socat](https://github.com/3ndG4me/socat) | Çok amaçlı röle (netcat++). | A | `pacman` |
| [speedtest-cli](https://github.com/sivel/speedtest-cli) | Ookla hız testi CLI. | A | `pacman` |
| [sshm](https://github.com/Gu1llaum-3/sshm) | SSH sunucularını yöneten şık terminal aracı. | D | `manual` |
| [sshs](https://github.com/quantumsheep/sshs) | SSH ayarlarındaki sunuculara terminal arayüzünden bağlanır. | A | `brew` |
| [sshuttle](https://github.com/sshuttle/sshuttle) | SSH bağlantısı üzerinden basit bir VPN gibi trafik yönlendirir. | A | `brew` |
| [sshx](https://github.com/ekzhang/sshx) | Terminali web üzerinden başkalarıyla canlı ve ortak kullanır. | A | `brew` |
| [step](https://smallstep.com/cli/) | Sertifika ve PKI işlemleri için smallstep CLI. | A | `pacman` |
| [surge](https://github.com/SurgeDM/Surge) | Hızlı terminal indirme yöneticisi. | D | `manual` |
| [Syncthing](https://syncthing.net/) | Cihazlar arasında sürekli dosya eşitleme. | A | `pacman` |
| [Tailscale](https://tailscale.com/) | Tailscale, WireGuard® tabanlı özel ağları kolaylaştıran açık kaynak istemcidir: tailscaled arka plan hizmeti ve tailscale CLI ile cihazları tailnet’e bağlar, durum ve IP tanılaması yapar. Paketler pkgs.tailscale.com üzerinden sunulur. Nova bir VPN değildir; Tailscale makinenizi kimlik doğrulamalı şifreli mesh ağına ekler (elevated kurulum gerekir). | A | `pacman` |
| [tcpdump](https://www.tcpdump.org/) | Paket yakalama. | A | `pacman` |
| [termshark](https://github.com/gcla/termshark) | Wireshark/tshark için terminal arayüzü. | A | `brew` |
| [torrra](https://github.com/stabldev/torrra) | Terminalden torrent arayıp indirir. | A | `brew` |
| [tproxy](https://github.com/kevwan/tproxy) | TCP bağlantılarını vekil olarak dinleyip analiz eder. | A | `brew` |
| [trippy](https://github.com/fujiapple852/trippy) | mtr benzeri modern ağ tanılama aracı (trip). | C | `cargo` |
| [trurl](https://github.com/curl/trurl) | URL'leri ayrıştırır ve parçalarını düzenler. | A | `brew` |
| [trzsz-ssh](https://github.com/trzsz/trzsz-ssh) | Dosya aktarımı ve sunucu seçimi gibi eklerle gelen ssh istemcisi. | A | `brew` |
| [ttl](https://github.com/lance0/ttl) | Canlı terminal arayüzlü modern traceroute. | A | `brew` |
| [ttyd](https://github.com/tsl0922/ttyd) | Terminalini web tarayıcısı üzerinden paylaşır. | A | `brew` |
| [unison](https://github.com/bcpierce00/unison) | İki klasörü iki yönlü eşitleyen dosya eşitleme aracı. | A | `brew` |
| [updo](https://github.com/Owloops/updo) | Uyarı destekli uptime izleme CLI aracı. | A | `brew` |
| [upterm](https://github.com/owenthereal/upterm) | Terminali güvenli biçimde başkalarıyla paylaşır. | A | `brew` |
| [wavemon](https://github.com/uoaerg/wavemon) | Kablosuz ağ sinyal ve istatistik izleyici. | A | `pacman` |
| [wget](https://www.gnu.org/software/wget/) | Dosya indirme aracı. | A | `apt` |
| [whois](https://github.com/rfc1036/whois) | WHOIS sorgu aracı. | A | `pacman` |
| [WireGuard tools](https://www.wireguard.com/) | wireguard-tools, modern VPN tüneli WireGuard için kullanıcı alanı araçlarını sağlar: wg ile anahtar üretimi ve arayüz yapılandırması, wg-quick ile hızlı up/down. Kernel veya wireguard-go üzerinden çalışır; SSH benzeri genel anahtar değişimiyle kurulur, IPsec/OpenVPN’e göre daha sade ve performanslıdır. Nova ağ tüneli kurmaz; bu paket WireGuard arayüzlerini yönetir (root/CAP_NET_ADMIN). | A | `pacman` |
| [wishlist](https://github.com/charmbracelet/wishlist) | Birden fazla SSH ucu için tek giriş noktası (Charm). | A | `pacman` |
| [wuzz](https://github.com/asciimoo/wuzz) | HTTP isteklerini etkileşimli olarak hazırlayıp incelemeye yarar. | A | `apt` |
| [xxh](https://github.com/xxh/xxh) | SSH ile bağlandığın sunucuya kendi kabuğunu ve ayarlarını götürür. | A | `brew` |
| [zrok](https://github.com/openziti/zrok) | Yerel servisleri ve dosyaları güvenli biçimde internete açar. | A | `brew` |

<a id="containers"></a>

### Konteyner

Docker, Kubernetes, and container inspection tools.

| App | Description | Trust | Install |
|-----|-------------|:-----:|---------|
| [Apptainer](https://apptainer.org/) | HPC için tek dosyalık konteynerler (Singularity devamı). | D | `manual` |
| [buildah](https://buildah.io/) | OCI imaj oluşturma aracı. | A | `pacman` |
| [cdebug](https://github.com/iximiuz/cdebug) | Çalışan konteynerlere debug kabuğu. | D | `manual` |
| [crane](https://github.com/google/go-containerregistry) | Konteyner imajlarını kayıt defterinde inceler ve kopyalar. | A | `brew` |
| [crictl](https://github.com/kubernetes-sigs/cri-tools) | Kubernetes CRI çalışma zamanları için hata ayıklama CLI'ı. | A | `pacman` |
| [ctop](https://github.com/bcicen/ctop) | Konteynerler için top benzeri metrik arayüzü. | A | `brew` |
| [DevPod](https://devpod.sh/) | Herhangi bir altyapıda devcontainer geliştirme ortamları. | D | `manual` |
| [distrobox](https://github.com/89luca89/distrobox) | Herhangi bir Linux dağıtımını terminalde kullanmayı sağlar. | A | `pacman` |
| [dive](https://github.com/wagoodman/dive) | Konteyner imaj katmanlarını keşfeder. | A | `brew` |
| [docker](https://www.docker.com/) | Docker Engine CLI istemcisi. | A | `pacman` |
| [docker-compose](https://docs.docker.com/compose/) | Docker Compose V2 eklentisi (compose). | A | `pacman` |
| [Dockle](https://github.com/goodwithtech/dockle) | Konteyner imajlarını güvenlik en iyi uygulamalarına göre denetler. | D | `manual` |
| [dockly](https://github.com/lirantal/dockly) | Docker konteyner ve servis yönetimi için immersive TUI. | A | `brew` |
| [dry](https://github.com/moncho/dry) | Docker ve Docker Swarm için terminal yöneticisi. | D | `manual` |
| [dtop](https://github.com/amir20/dtop) | Birden fazla host üzerinde Docker izleme terminal panosu. | A | `brew` |
| [ducker](https://github.com/robertpsoane/ducker) | k9s tarzı Docker yönetim TUI'si. | A | `pacman` |
| [e1s](https://github.com/keidarcy/e1s) | AWS ECS yönetimi için k9s esinli TUI. | A | `brew` |
| [hadolint](https://github.com/hadolint/hadolint) | Dockerfile linter. | A | `brew` |
| [Helm](https://helm.sh/) | Kubernetes paket yöneticisi. | A | `brew` |
| [helmfile](https://github.com/helmfile/helmfile) | Helm release bildirimsel dağıtım. | A | `pacman` |
| [Incus](https://linuxcontainers.org/incus/) | Sistem konteynerleri ve sanal makineler yöneticisi (LXD devamı). | A | `pacman` |
| [k3d](https://k3d.io/) | Docker içinde hafif k3s Kubernetes kümeleri kurar. | A | `brew` |
| [k9s](https://k9scli.io/) | Kubernetes kümelerini yönetmek için terminal panosu. | A | `brew` |
| [kdash](https://github.com/kdash-rs/kdash) | Kubernetes için basit ve hızlı pano. | C | `cargo` |
| [kind](https://kind.sigs.k8s.io/) | Docker içinde yerel Kubernetes kümeleri. | A | `pacman` |
| [Kompose](https://kompose.io/) | docker-compose dosyalarını Kubernetes kaynaklarına çevirir. | A | `brew` |
| [ktop](https://github.com/vladimirvivien/ktop) | Kubernetes için top benzeri izleyici. | D | `manual` |
| [kubecolor](https://github.com/kubecolor/kubecolor) | kubectl çıktısını renklendirir. | A | `brew` |
| [kubeconform](https://github.com/yannh/kubeconform) | Kubernetes YAML dosyalarını şemaya göre doğrular. | A | `brew` |
| [kubectl](https://kubernetes.io/docs/reference/kubectl/) | Kubernetes komut satırı aracı. | A | `brew` |
| [kubectx](https://github.com/ahmetb/kubectx) | Kubernetes context/namespace değiştirici. | A | `pacman` |
| [kubens](https://github.com/ahmetb/kubectx) | Kubernetes namespace değiştirici. | A | `pacman` |
| [Kubeshark](https://kubeshark.co/) | Kubernetes ağ trafiğini canlı izler (Wireshark benzeri). | A | `brew` |
| [kubetui](https://github.com/sarub0b0/kubetui) | Kubernetes kaynakları için TUI. | C | `cargo` |
| [kubie](https://github.com/sbstp/kubie) | Kubernetes bağlam ve namespace'leri arasında güvenli geçiş. | A | `brew` |
| [kustomize](https://kustomize.io/) | Kubernetes YAML özelleştirme. | A | `pacman` |
| [lazydocker](https://github.com/jesseduffield/lazydocker) | Docker konteynerleri, imajları ve günlükleri için terminal arayüzü. | B | `download_archive` |
| [lfk](https://github.com/janosmiko/lfk) | Kubernetes kaynaklarını gezmek için klavye odaklı TUI. | A | `brew` |
| [minikube](https://minikube.sigs.k8s.io/) | Yerel Kubernetes kümesi. | A | `pacman` |
| [nerdctl](https://github.com/containerd/nerdctl) | containerd için Docker uyumlu CLI. | A | `pacman` |
| [Oxker](https://github.com/mrjackwills/oxker) | Docker konteyner yönetimi için hafif TUI. | C | `cargo` |
| [podman](https://podman.io/) | Kök gerektirmeyen konteyner motoru. | A | `pacman` |
| [podman-tui](https://github.com/containers/podman-tui) | Podman için resmi terminal kullanıcı arayüzü. | A | `brew` |
| [Popeye](https://popeyecli.io/) | Kubernetes kümesindeki yanlış yapılandırmaları raporlar. | A | `brew` |
| [quickemu](https://github.com/quickemu-project/quickemu) | Windows, macOS ve Linux sanal makinelerini tek komutla indirip çalıştırır. | D | `manual` |
| [regctl](https://github.com/regclient/regclient) | Konteyner kayıt defteri CLI. | D | `manual` |
| [sen](https://github.com/TomasTomecek/sen) | Docker engine için terminal kullanıcı arayüzü. | C | `pipx` |
| [Skaffold](https://skaffold.dev/) | Kubernetes uygulamalarını derle-yayınla döngüsünde otomatikleştirir. | A | `brew` |
| [skopeo](https://github.com/containers/skopeo) | Konteyner imajı inceleme/taşıma. | A | `pacman` |
| [stern](https://github.com/stern/stern) | Çoklu pod log kuyruğu. | A | `pacman` |
| [Tilt](https://tilt.dev/) | Kubernetes için anlık yenilemeli geliştirme ortamı. | A | `brew` |
| [wander](https://github.com/robinovitch61/wander) | HashiCorp Nomad için terminal TUI. | A | `brew` |

<a id="database"></a>

### Veritabanı

Database CLIs, TUI clients, and query helpers.

| App | Description | Trust | Install |
|-----|-------------|:-----:|---------|
| [Atlas](https://atlasgo.io/) | Veritabanı şemasını kodla yöneten göç aracı. | A | `brew` |
| [chdig](https://github.com/azat/chdig) | ClickHouse için TUI keşif aracı. | A | `brew` |
| [ClickHouse](https://clickhouse.com/) | Analitik veritabanı ve clickhouse-client istemcisi. | D | `manual` |
| [csvkit](https://github.com/wireservice/csvkit) | CSV dosyalarını dönüştürmek ve incelemek için araç takımı. | A | `apt` |
| [csvtk](https://github.com/shenwei356/csvtk) | CSV ve TSV dosyaları için hızlı araç takımı. | A | `brew` |
| [dasel](https://github.com/TomWright/dasel) | JSON, YAML, TOML, XML ve CSV verisini tek sözdizimiyle sorgular ve düzenler. | A | `brew` |
| [datasette](https://datasette.io/) | SQLite’ı web/API olarak yayınla. | C | `pipx` |
| [dblab](https://github.com/danvergara/dblab) | Komut satırı meraklıları için veritabanı istemcisi TUI. | A | `brew` |
| [dbmate](https://github.com/amacneil/dbmate) | Dilden bağımsız veritabanı göç (migration) aracı. | A | `brew` |
| [dolphie](https://github.com/charles-001/dolphie) | MySQL/MariaDB için gerçek zamanlı analitik TUI. | A | `brew` |
| [dolt](https://github.com/dolthub/dolt) | Git gibi sürüm kontrolü olan SQL veritabanı. | A | `brew` |
| [DuckDB](https://duckdb.org/) | Gömülü analitik veritabanı; CSV/Parquet üzerinde SQL. | A | `brew` |
| [etcdctl](https://etcd.io/) | etcd anahtar-değer kümesini yönetir. | A | `apt` |
| [gobang](https://github.com/TaKO8Ki/gobang) | Çok platformlu TUI veritabanı yönetim aracı. | C | `cargo` |
| [gojq](https://github.com/itchyny/gojq) | Go ile yazılmış jq uyarlaması. | A | `brew` |
| [gron](https://github.com/tomnomnom/gron) | JSON'u satır satır yazarak grep ile aranabilir hâle getirir. | A | `brew` |
| [Harlequin](https://github.com/tconbeer/harlequin) | Terminal için SQL IDE. | C | `pipx` |
| [InfluxDB CLI](https://docs.influxdata.com/influxdb/) | InfluxDB zaman serisi veritabanı istemcisi (influx). | A | `brew` |
| [iredis](https://github.com/laixintao/iredis) | Otomatik tamamlamalı Redis terminal istemcisi. | C | `pipx` |
| [jaq](https://github.com/01mf02/jaq) | jq'nun daha hızlı ve tutarlı bir benzeri. | A | `brew` |
| [jc](https://github.com/kellyjonbrazil/jc) | Yaygın komutların çıktısını JSON'a çevirir. | A | `brew` |
| [jid](https://github.com/simeji/jid) | JSON içinde etkileşimli olarak adım adım gezinmeyi sağlar. | A | `brew` |
| [jnv](https://github.com/ynqa/jnv) | JSON verisini jq filtresiyle etkileşimli olarak süzer. | A | `brew` |
| [jo](https://github.com/jpmens/jo) | Kabuktan kolayca JSON çıktısı üretir. | A | `brew` |
| [lazysql](https://github.com/jorgerojas26/lazysql) | Veritabanlarını gezmek için terminal arayüzü. | D | `manual` |
| [litecli](https://litecli.com/) | SQLite için otomatik tamamlamalı CLI. | C | `pipx` |
| [MariaDB istemcisi](https://mariadb.org/) | MariaDB/MySQL sunucularına bağlanan komut satırı istemcisi. | A | `pacman` |
| [mongosh](https://www.mongodb.com/docs/mongodb-shell/) | MongoDB kabuğu. | C | `npm` |
| [mycli](https://github.com/dbcli/mycli) | Otomatik tamamlama özellikli MySQL/MariaDB istemcisi. | C | `pipx` |
| [pg_activity](https://github.com/dalibo/pg_activity) | PostgreSQL sunucu etkinliğini izleyen etkileşimli terminal aracı (Dalibo). Çalışan, bekleyen ve bloke eden sorguları canlı listeler; CPU/bellek/IO, TPS, kilitler ve geçici dosya boyutunu gösterir. Sorguları iptal veya sonlandırabilir; CSV çıktısı, profiller (narrow/wide/minimal) ve AWS RDS seçenekleri vardır. Yerel veya uzak bağlantı; tam sistem bilgisi için postgres kullanıcısı önerilir. | C | `pipx` |
| [pgcli](https://github.com/dbcli/pgcli) | Otomatik tamamlama özellikli PostgreSQL istemcisi. | C | `pipx` |
| [pspg](https://github.com/okbob/pspg) | psql ve mysql çıktıları için tablo dostu sayfalayıcı. | A | `apt` |
| [psql](https://www.postgresql.org/) | PostgreSQL etkileşimli terminal. | A | `pacman` |
| [rainfrog](https://github.com/achristmascarl/rainfrog) | Postgres, MySQL ve SQLite için veritabanı TUI. | C | `cargo` |
| [redis-cli](https://redis.io/) | Redis CLI. | A | `pacman` |
| [roapi](https://github.com/roapi/roapi) | CSV, JSON ve Parquet dosyalarından kodsuz API sunar. | A | `brew` |
| [sq](https://github.com/neilotoole/sq) | Farklı veritabanları ve dosyalar üzerinde jq tarzı sorgu çalıştırır. | A | `brew` |
| [SQLFluff](https://sqlfluff.com/) | SQL için linter ve biçimlendirici. | A | `brew` |
| [sqlit](https://github.com/Maxteabag/sqlit) | SQL veritabanlarına bağlanmak için kullanımı kolay terminal arayüzü. | C | `pipx` |
| [sqlite-utils](https://sqlite-utils.datasette.io/) | SQLite CLI yardımcıları. | C | `pipx` |
| [sqlite3](https://www.sqlite.org/) | SQLite komut satırı kabuğu. | A | `apt` |
| [usql](https://github.com/xo/usql) | Çoklu veritabanı için evrensel SQL CLI. | D | `manual` |
| [Valkey](https://valkey.io/) | Redis uyumlu anahtar-değer deposu ve valkey-cli. | A | `pacman` |
| [xq](https://github.com/sibprogrammer/xq) | XML ve HTML'i güzelleştirir ve içinden veri çeker. | A | `brew` |

<a id="security"></a>

### Güvenlik

Crypto, secrets, scanners, and signing tooling.

| App | Description | Trust | Install |
|-----|-------------|:-----:|---------|
| [age](https://github.com/FiloSottile/age) | Basit, modern ve güvenli dosya şifreleme aracı. | A | `apt` |
| [binsider](https://github.com/orhun/binsider) | Linux ikili dosyalarını analiz eden TUI. | C | `cargo` |
| [binwalk](https://github.com/ReFirmLabs/binwalk) | Firmware ve ikili dosyalarda gömülü verileri bulur. | A | `pacman` |
| [Bitwarden CLI](https://bitwarden.com/help/cli/) | Bitwarden parola kasasına terminalden erişim. | A | `pacman` |
| [Checkov](https://www.checkov.io/) | Terraform, Kubernetes ve Dockerfile güvenlik taraması. | A | `brew` |
| [ClamAV](https://www.clamav.net/) | Açık kaynak virüs tarayıcı. | A | `pacman` |
| [cosign](https://github.com/sigstore/cosign) | Sigstore ile konteyner ve artefakt imzalama / doğrulama. | A | `pacman` |
| [cotp](https://github.com/replydev/cotp) | Şifreli komut satırı TOTP/HOTP kimlik doğrulayıcı. | A | `pacman` |
| [Fail2ban](https://github.com/fail2ban/fail2ban) | Kaba kuvvet denemelerini günlüklerden tespit edip engeller. | A | `pacman` |
| [feroxbuster](https://github.com/epi052/feroxbuster) | Rust ile yazılmış hızlı içerik keşif aracı. | A | `brew` |
| [ffuf](https://github.com/ffuf/ffuf) | Hızlı web fuzzer; dizin ve parametre keşfi. | A | `apt` |
| [gitleaks](https://github.com/gitleaks/gitleaks) | Git depolarında sızdırılmış sır ve anahtar tarayıcısı. | A | `pacman` |
| [Gobuster](https://github.com/OJ/gobuster) | Web dizinleri, DNS alt alan adları ve vhost keşfi. | A | `apt` |
| [gocryptfs](https://github.com/rfjakob/gocryptfs) | Klasörleri şifreli olarak saklayan dosya sistemi. | A | `brew` |
| [gopass](https://github.com/gopasspw/gopass) | Ekipler için Unix parola yöneticisi (pass uyumlu). | A | `pacman` |
| [gpg-tui](https://github.com/orhun/gpg-tui) | GnuPG için terminal kullanıcı arayüzü. | C | `cargo` |
| [grype](https://github.com/anchore/grype) | Konteyner imajı ve dosya sistemi güvenlik açığı tarayıcısı (Anchore). | A | `brew` |
| [hashcat](https://hashcat.net/hashcat/) | Gelişmiş parola kurtarma. | A | `pacman` |
| [httpx (ProjectDiscovery)](https://github.com/projectdiscovery/httpx) | Çok sayıda web sunucusunu hızlıca yoklar. | A | `brew` |
| [hydra](https://github.com/vanhauser-thc/thc-hydra) | Ağ oturum açma denetleyici. | A | `pacman` |
| [John the Ripper](https://www.openwall.com/john/) | Parola kırma aracı. | A | `pacman` |
| [KeePassXC CLI](https://keepassxc.org/) | KeePass veritabanlarını terminalden yönetir. | A | `pacman` |
| [landrun](https://github.com/Zouuup/landrun) | Programları Landlock ile yetkisiz bir kum havuzunda çalıştırır. | A | `brew` |
| [Lynis](https://cisofy.com/lynis/) | Linux sistem güvenliğini denetler ve öneriler verir. | A | `pacman` |
| [masscan](https://github.com/robertdavidgraham/masscan) | Çok hızlı port tarayıcı. | A | `pacman` |
| [minisign](https://github.com/jedisct1/minisign) | Dosyaları basitçe imzalar ve imzaları doğrular. | A | `brew` |
| [nikto](https://github.com/sullo/nikto) | Web sunucu tarayıcı. | A | `pacman` |
| [Nuclei](https://github.com/projectdiscovery/nuclei) | ProjectDiscovery’nin YAML şablonlarıyla çalışan yüksek performanslı güvenlik açığı tarayıcısı. Topluluk şablonlarıyla gerçekçi adımlarla doğrulama yaparak yanlış pozitifleri azaltmayı hedefler; TCP/DNS/HTTP/SSL ve daha fazla protokol, paralel tarama ve CI/CD entegrasyonu destekler. Nova tarayıcı değildir; Nuclei hedeflerde şablon tabanlı güvenlik taraması çalıştırır (yalnızca yetkili sistemlerde kullanın). | B | `download_archive` |
| [osv-scanner](https://github.com/google/osv-scanner) | OSV veritabanı ile bağımlılık güvenlik açığı tarayıcısı. | A | `pacman` |
| [ots](https://github.com/sniptt-official/ots) | Şifreli sırları tek kullanımlık bağlantıyla paylaşır. | A | `brew` |
| [pass](https://www.passwordstore.org/) | Unix parola yöneticisi (the standard unix password manager). | A | `apt` |
| [prs](https://github.com/timvisee/prs) | GPG ve git senkronlu parola yöneticisi CLI. | A | `brew` |
| [radare2](https://www.radare.org/) | Tersine mühendislik ve ikili analiz çatısı. | A | `pacman` |
| [rbw](https://github.com/doy/rbw) | Resmi olmayan Bitwarden komut satırı istemcisi. | A | `pacman` |
| [rkhunter](https://rkhunter.sourceforge.net/) | Rootkit ve şüpheli değişiklik tarayıcı. | A | `apt` |
| [Semgrep](https://github.com/semgrep/semgrep) | Semgrep, kodda hata ve güvenlik sorunlarını arayan hızlı açık kaynak statik analiz (SAST) aracıdır: 30+ dil, semantik arama (grep gibi ama AST duyarlı), IDE/pre-commit/CI kullanımı. Kurallar yazdığınız koda benzer; varsayılan olarak kod yüklenmez. Community Edition dosya/fonksiyon sınırlıdır. Nova kod tarayıcısı değildir; Semgrep depoda güvenlik ve kalite kurallarını uygular. | C | `pipx` |
| [snallygaster](https://github.com/hannob/snallygaster) | Web sunucularında açıkta kalmış gizli dosyaları tarar. | C | `pipx` |
| [socialscan](https://github.com/iojw/socialscan) | Bir kullanıcı adı veya e-postanın sitelerde kayıtlı olup olmadığını kontrol eder. | C | `pipx` |
| [sops](https://github.com/getsops/sops) | Mozilla/CNCF sırları şifreleme aracı (YAML/JSON/ENV). | A | `brew` |
| [sqlmap](https://sqlmap.org/) | SQL enjeksiyon test aracı. | A | `pacman` |
| [ssh-audit](https://github.com/jtesta/ssh-audit) | SSH sunucu ve istemci yapılandırmasını denetler. | A | `pacman` |
| [sshamble](https://github.com/runZeroInc/sshamble) | SSH sunucularını güvenlik açıklarına karşı test eder. | D | `manual` |
| [subfinder](https://github.com/projectdiscovery/subfinder) | Pasif kaynaklardan alt alan adlarını bulur. | A | `brew` |
| [syft](https://github.com/anchore/syft) | Konteyner ve dosya sistemlerinden SBOM üretici (Anchore). | A | `pacman` |
| [teller](https://github.com/tellerops/teller) | Gizli anahtarları farklı kasalardan alıp komutlara güvenle verir. | A | `brew` |
| [testssl.sh](https://testssl.sh/) | Sunucunun TLS/SSL yapılandırmasını test eder. | A | `pacman` |
| [Trivy](https://trivy.dev/) | Konteyner, FS ve Git deposu güvenlik tarayıcısı. | A | `brew` |
| [TruffleHog](https://github.com/trufflesecurity/trufflehog) | Depolarda ve dosyalarda sızmış gizli anahtarları bulur. | A | `brew` |
| [tshark](https://www.wireshark.org/) | Wireshark CLI (tshark). | A | `pacman` |
| [urlhunter](https://github.com/utkusen/urlhunter) | Kısaltılmış bağlantılarda açığa çıkmış URL'leri arar. | D | `manual` |
| [Vault CLI](https://www.vaultproject.io/) | HashiCorp Vault komut satırı istemcisi. | A | `brew` |
| [vet](https://github.com/safedep/vet) | Açık kaynak bağımlılıklarını zararlı paketlere karşı denetler. | A | `brew` |
| [YubiKey Manager](https://github.com/Yubico/yubikey-manager) | YubiKey cihazlarını yapılandırır. | A | `pacman` |

<a id="media"></a>

### Medya

Audio, video, and image terminal tools.

| App | Description | Trust | Install |
|-----|-------------|:-----:|---------|
| [agg](https://github.com/asciinema/agg) | asciinema kayıtlarını GIF'e dönüştürür. | A | `brew` |
| [beets](https://beets.io/) | Müzik arşivini etiketler, düzenler ve yönetir. | A | `pacman` |
| [bookokrat](https://github.com/bugzmanov/bookokrat) | EPUB ve PDF kitapları terminalde okur. | A | `brew` |
| [carbon-now-cli](https://github.com/mixn/carbon-now-cli) | Kod parçalarından şık görseller üretir. | C | `npm` |
| [catimg](https://github.com/posva/catimg) | Görselleri 256 renkli terminalde yazdırır. | A | `pacman` |
| [cava](https://github.com/karlstav/cava) | Konsol tabanlı ses görselleştirici. | A | `apt` |
| [cliamp](https://github.com/bjarneo/cliamp) | Winamp'tan esinlenen terminal müzik çalar. | D | `manual` |
| [cmus](https://cmus.github.io/) | Hafif ncurses müzik çalar. | A | `apt` |
| [epr](https://github.com/wustho/epr) | EPUB kitaplarını terminalde okur. | A | `brew` |
| [ffmpeg](https://ffmpeg.org/) | Ses/video dönüştürme ve işleme araç seti. | A | `apt` |
| [freeze](https://github.com/charmbracelet/freeze) | Kod ve terminal çıktısından görüntü üreten Charm aracı. | A | `brew` |
| [gallery-dl](https://github.com/mikf/gallery-dl) | Görsel galerilerini ve koleksiyonları indirir. | A | `pacman` |
| [gifsicle](https://www.lcdf.org/gifsicle/) | GIF animasyonlarını düzenler ve küçültür. | A | `pacman` |
| [gowall](https://github.com/Achno/gowall) | Duvar kâğıtlarını seçtiğin renk temasına dönüştürür. | A | `brew` |
| [HandBrakeCLI](https://handbrake.fr/) | Video dosyalarını farklı biçimlere dönüştürür. | A | `pacman` |
| [imgp](https://github.com/jarun/imgp) | Görselleri toplu olarak yeniden boyutlandırır ve döndürür. | A | `brew` |
| [jp2a](https://github.com/cslarsen/jp2a) | JPEG görsellerini ASCII sanata dönüştürür. | A | `pacman` |
| [jpegoptim](https://github.com/tjko/jpegoptim) | JPEG dosyalarını optimize eder. | A | `pacman` |
| [kew](https://github.com/ravachol/kew) | Terminalde hızlı ve şık müzik çalar. | A | `brew` |
| [lux](https://github.com/iawia002/lux) | Pek çok siteden video indiren hızlı komut satırı aracı. | A | `brew` |
| [mcat](https://github.com/Skardyy/mcat) | Görsel, video, PDF ve Markdown'u terminalde gösterir. | A | `brew` |
| [MOC](https://moc.daper.net/) | Konsol ses çalar (mocp). | A | `apt` |
| [mpc](https://www.musicpd.org/clients/mpc/) | MPD için minimalist komut satırı istemcisi. | A | `pacman` |
| [MPD](https://www.musicpd.org/) | Arka planda çalışan müzik çalar sunucusu. | A | `pacman` |
| [mpv](https://mpv.io/) | Özgür, açık kaynaklı medya oynatıcı (CLI/TUI dostu). | A | `apt` |
| [musikcube](https://musikcube.com/) | Terminal müzik çalar ve akış sunucusu. | A | `brew` |
| [ncmpcpp](https://github.com/ncmpcpp/ncmpcpp) | MPD için özellikli müzik istemcisi. | A | `pacman` |
| [ncspot](https://github.com/hrkfdn/ncspot) | Spotify için ncurses istemcisi. | C | `cargo` |
| [oxipng](https://github.com/oxipng/oxipng) | PNG dosyalarını kayıpsız küçültür. | A | `pacman` |
| [pastel](https://github.com/sharkdp/pastel) | Renkleri üretir, dönüştürür ve terminalde önizler. | A | `brew` |
| [playerctl](https://github.com/altdesktop/playerctl) | MPRIS medya oynatıcı denetleyicisi (Spotify, VLC, …). | A | `pacman` |
| [pngquant](https://pngquant.org/) | PNG dosyalarını kayıplı ama göze fark ettirmeden küçültür. | A | `pacman` |
| [pyradio](https://github.com/coderholic/pyradio) | Terminalde internet radyosu dinler. | C | `pipx` |
| [rclip](https://github.com/yurijmikhalevich/rclip) | Görselleri yazdığın tarife göre yerelde arar. | D | `manual` |
| [spotatui](https://github.com/LargeModGames/spotatui) | Spotify'ı terminalden kontrol eden müzik çalar. | C | `cargo` |
| [spotDL](https://github.com/spotDL/spotify-downloader) | Spotify listelerindeki şarkıları eşleşen kaynaklardan indirir. | C | `pipx` |
| [spotify-player](https://github.com/aome510/spotify-player) | Özellikli Spotify terminal oynatıcısı (spotify-tui'nin yerine). | A | `pacman` |
| [Streamlink](https://streamlink.github.io/) | Canlı yayınları medya oynatıcıda açar. | A | `pacman` |
| [svgo](https://github.com/svg/svgo) | SVG dosyalarını gereksiz verilerden arındırıp küçültür. | A | `brew` |
| [t-rec](https://github.com/sassman/t-rec-rs) | Terminal kaydını GIF veya MP4 olarak çeker. | A | `brew` |
| [tdf](https://github.com/itsjunetime/tdf) | PDF dosyalarını terminalde görüntüler. | A | `brew` |
| [TerminalImageViewer](https://github.com/stefanhaustein/TerminalImageViewer) | Görselleri terminalde renkli olarak gösterir. | A | `brew` |
| [termusic](https://github.com/tramhao/termusic) | Rust terminal müzik çalar. | C | `cargo` |
| [timg](https://github.com/hzeller/timg) | Terminal görüntü ve video görüntüleyici. | A | `brew` |
| [Ueberzug++](https://github.com/jstkdng/ueberzugpp) | Terminalde resim göstermek için yardımcı (dosya yöneticileri için). | A | `pacman` |
| [viu](https://github.com/atanunq/viu) | Basit terminal görüntü görüntüleyici. | A | `pacman` |
| [wiremix](https://github.com/tsowell/wiremix) | PipeWire için terminal ses karıştırıcı. | C | `cargo` |
| [yewtube](https://github.com/mps-youtube/yewtube) | Terminalden YouTube'da arama yapıp müzik ve video oynatır. | A | `brew` |
| [YouTube TUI](https://github.com/Siriusmart/youtube-tui) | Şık bir terminal YouTube arayüzü. | C | `cargo` |
| [youtube-viewer](https://github.com/trizen/youtube-viewer) | Hafif terminal YouTube istemcisi. | D | `manual` |
| [yt-dlp](https://github.com/yt-dlp/yt-dlp) | YouTube ve diğer sitelerden video/ses indirme aracı. | A | `apt` |
| [ytfzf](https://github.com/pystardust/ytfzf) | YouTube arama/oynatma (fzf). | A | `pacman` |
| [zbar](https://github.com/mchehab/zbar) | Görsellerdeki barkod ve QR kodları okur. | A | `brew` |

<a id="messaging"></a>

### Mesajlaşma

IRC, Matrix, and chat terminal clients.

| App | Description | Trust | Install |
|-----|-------------|:-----:|---------|
| [aerc](https://aerc-mail.org/) | E-posta için zarif terminal istemcisi. | A | `apt` |
| [Alpine](https://alpineapp.email/) | Kolay kullanımlı klasik terminal e-posta istemcisi. | A | `apt` |
| [catgirl](https://git.causal.agency/catgirl/about/) | Sade ve hızlı TLS IRC istemcisi. | A | `apt` |
| [concord](https://github.com/chojs23/concord) | Discord için terminal istemcisi. | A | `brew` |
| [discordo](https://github.com/ayn2op/discordo) | Hafif Discord TUI. | D | `manual` |
| [endcord](https://github.com/sparklost/endcord) | Discord için hafif terminal istemcisi. | D | `manual` |
| [gomuks](https://github.com/tulir/gomuks) | Matrix için terminal istemcisi. | D | `manual` |
| [gurk](https://github.com/boxdot/gurk-rs) | Signal için terminal sohbet istemcisi. | C | `cargo` |
| [himalaya](https://github.com/pimalaya/himalaya) | E-posta için CLI; MUA ile birlikte kullanılabilir. | C | `cargo` |
| [iamb](https://github.com/ulyssa/iamb) | Vim kullanıcıları için Matrix istemcisi. | A | `brew` |
| [irssi](https://irssi.org/) | Modüler IRC istemcisi. | A | `apt` |
| [isync](https://isync.sourceforge.io/) | IMAP ve Maildir posta kutusu senkronizasyonu (mbsync). | A | `pacman` |
| [mblaze](https://github.com/leahneukirchen/mblaze) | Maildir e-postaları için Unix tarzı araç seti. | A | `apt` |
| [meli](https://meli-email.org/) | Hızlı, yapılandırılabilir terminal e-posta istemcisi. | C | `cargo` |
| [mutt](https://www.mutt.org/) | Küçük ama güçlü metin tabanlı e-posta istemcisi. | A | `pacman` |
| [nchat](https://github.com/d99kris/nchat) | Telegram ve WhatsApp için terminal sohbet istemcisi. | D | `manual` |
| [NeoMutt](https://neomutt.org/) | Mutt'un gelişmiş e-posta istemcisi çatalı. | A | `apt` |
| [nomadnet](https://github.com/markqvist/NomadNet) | Reticulum ağı üzerinde merkezsiz mesajlaşma ve sayfa paylaşımı. | C | `pipx` |
| [notmuch](https://notmuchmail.org/) | Hızlı, etiket tabanlı e-posta indeksleyici ve arayüz. | A | `pacman` |
| [offlineimap](https://github.com/OfflineIMAP/offlineimap3) | İki depo arasında e-posta senkronizasyonu. | A | `pacman` |
| [pop](https://github.com/charmbracelet/pop) | Terminalden e-posta gönderen Charm aracı. | A | `brew` |
| [profanity](https://profanity-im.github.io/) | Konsol XMPP istemcisi. | A | `pacman` |
| [senpai](https://git.sr.ht/~delthas/senpai) | Modern IRC istemcisi. | A | `pacman` |
| [signal-cli](https://github.com/AsamK/signal-cli) | Signal için resmi olmayan komut satırı istemcisi. | D | `manual` |
| [ssh-chat](https://github.com/shazow/ssh-chat) | SSH üzerinden çalışan sohbet sunucusu. | D | `manual` |
| [tdl](https://github.com/iyear/tdl) | Telegram'dan toplu dosya indirme ve aktarma aracı. | D | `manual` |
| [tgt](https://github.com/FedericoBruzzone/tgt) | Telegram için terminal istemcisi. | C | `cargo` |
| [tiny](https://github.com/osa1/tiny) | Rust IRC istemcisi. | A | `pacman` |
| [toot](https://github.com/ihabunek/toot) | Mastodon CLI istemcisi. | A | `pacman` |
| [toxic](https://github.com/JFreegman/toxic) | Tox ağı için terminal sohbet istemcisi. | A | `apt` |
| [tut](https://github.com/RasmusLindroth/tut) | Mastodon için TUI istemcisi. | A | `brew` |
| [urlscan](https://github.com/firecat53/urlscan) | Mutt ve terminal için URL seçici. | A | `pacman` |
| [WeeChat](https://weechat.org/) | Hafif ve genişletilebilir IRC / sohbet istemcisi. | A | `apt` |

<a id="productivity"></a>

### Verimlilik

Terminal multiplexers, notes, backup, and workflow helpers.

| App | Description | Trust | Install |
|-----|-------------|:-----:|---------|
| [Atuin](https://atuin.sh/) | Senkronize, aranabilir kabuk geçmişi. | A | `brew` |
| [autojump](https://github.com/wting/autojump) | Dizin atlama (öğrenen cd). | A | `apt` |
| [bagels](https://github.com/EnhancedJax/Bagels) | Terminal gider / bütçe takip TUI'si. | A | `brew` |
| [basalt](https://github.com/erikjuhani/basalt) | Obsidian notlarını terminalden yönetir. | D | `manual` |
| [borg](https://www.borgbackup.org/) | Tekilleştirmeli, sıkıştırmalı ve şifreli yedekleme (BorgBackup). | A | `pacman` |
| [calcure](https://github.com/anufrievroman/calcure) | Modern TUI takvim ve görev uygulaması. | A | `brew` |
| [calcurse](https://calcurse.org/) | Takvim ve yapılacaklar için metin arayüzü. | A | `apt` |
| [cheat](https://github.com/cheat/cheat) | Etkileşimli cheatsheet. | A | `brew` |
| [chezmoi](https://www.chezmoi.io/) | chezmoi, dotfile ve kişisel ayarları birden fazla makinede güvenli yöneten tek ikili araçtır. Şablonlar, parola yöneticisi entegrasyonu, age/gpg ile şifreleme, arşivden içe aktarma ve kurulum betikleri sunar. Yeni makinede init+apply; chezmoi update ile güncelleme. Nova yapılandırma senkronu değildir; chezmoi ev dizininizi git deposundan uygular. | A | `pacman` |
| [decktape](https://github.com/astefanutti/decktape) | HTML sunumlarını PDF'ye aktarır. | C | `npm` |
| [dnote](https://github.com/dnote/dnote) | Terminalden hızlıca not alan ve eşitleyen araç. | A | `brew` |
| [dstask](https://github.com/naggie/dstask) | Git ile eşitlenen terminal görev yöneticisi. | A | `brew` |
| [fasd](https://github.com/clvv/fasd) | Sık kullanılan dosya/dizin erişimi. | A | `pacman` |
| [gcalcli](https://github.com/insanum/gcalcli) | Google Takvim'i terminalden görüntüler ve düzenler. | A | `brew` |
| [Glow](https://github.com/charmbracelet/glow) | Terminalde Markdown okuyucu. | A | `brew` |
| [grit](https://github.com/climech/grit) | Ağaç yapısında görev yöneticisi. | D | `manual` |
| [gum](https://github.com/charmbracelet/gum) | Kabuk betikleri için güzel etkileşimli istemler. | A | `brew` |
| [howdoi](https://github.com/gleitz/howdoi) | Kod sorularına anında cevap. | C | `pipx` |
| [jira-cli](https://github.com/ankitpokhrel/jira-cli) | Jira kayıtlarını terminalden listeler, açar ve günceller. | A | `brew` |
| [jiratui](https://github.com/whyisdifficult/jiratui) | Jira için terminal arayüzü. | A | `brew` |
| [kb](https://github.com/gnebbia/kb) | Terminalde küçük bir bilgi bankası tutar. | C | `pipx` |
| [khal](https://lostpackets.de/khal/) | CalDAV tabanlı komut satırı takvim uygulaması. | A | `pacman` |
| [khard](https://github.com/lucc/khard) | CardDAV / vCard konsol adres defteri yöneticisi. | A | `pacman` |
| [Marp CLI](https://github.com/marp-team/marp-cli) | Markdown'dan HTML, PDF ve PowerPoint sunumu üretir. | A | `brew` |
| [mcfly](https://github.com/cantino/mcfly) | Akıllı kabuk geçmişi araması. | A | `pacman` |
| [mdp](https://github.com/visit1985/mdp) | Markdown dosyasından terminalde sunum yapar. | A | `brew` |
| [navi](https://github.com/denisidoro/navi) | Etkileşimli cheatsheet aracı. | C | `cargo` |
| [papis](https://github.com/papis/papis) | Belge ve kaynakça yöneticisi. | A | `brew` |
| [patat](https://github.com/jaspervdj/patat) | Markdown'dan terminalde sunum yapar. | A | `brew` |
| [restic](https://restic.net/) | Hızlı, güvenli ve verimli yedekleme aracı. | A | `pacman` |
| [screen](https://www.gnu.org/software/screen/) | GNU Screen — klasik terminal çoğullayıcı. | A | `pacman` |
| [slides](https://github.com/maaslalani/slides) | Markdown ile terminal sunumları. | A | `brew` |
| [Starship](https://starship.rs/) | Hızlı, özelleştirilebilir kabuk istemi. | A | `brew` |
| [taskbook](https://github.com/klaudiosinani/taskbook) | Terminalde görev, pano ve not tutmaya yarar. | D | `manual` |
| [taskwarrior-tui](https://github.com/kdheepak/taskwarrior-tui) | Taskwarrior için terminal kullanıcı arayüzü. | A | `pacman` |
| [thefuck](https://github.com/nvbn/thefuck) | Yanlış komutu düzeltme sihirbazı. | A | `pacman` |
| [timetrap](https://github.com/samg/timetrap) | Komut satırından çalışma süresi takibi yapar. | D | `manual` |
| [tldr-tealdeer](https://github.com/tealdeer-rs/tealdeer) | Hızlı tldr istemcisi (tealdeer). | A | `pacman` |
| [tmux](https://github.com/tmux/tmux) | Terminal çoğullayıcı; oturum, pencere ve panel yönetimi. | A | `apt` |
| [todoman](https://github.com/pimutils/todoman) | Standartlara dayalı basit CLI görev yöneticisi. | A | `pacman` |
| [tuios](https://github.com/Gaurav-Gosain/tuios) | Terminal içinde döşemeli pencere yöneticisi. | A | `brew` |
| [vdirsyncer](https://github.com/pimutils/vdirsyncer) | CalDAV ve CardDAV senkronizasyon aracı. | A | `pacman` |
| [wtfutil](https://wtfutil.com/) | Kişisel bilgi panosu; widget'larla terminal dashboard. | A | `brew` |
| [xleak](https://github.com/bgreenwell/xleak) | Excel dosyalarını terminalde görüntüler. | A | `brew` |
| [yadm](https://github.com/yadm-dev/yadm) | Yet Another Dotfiles Manager. | A | `pacman` |
| [yamlresume](https://github.com/yamlresume/yamlresume) | YAML dosyasından özgeçmiş (PDF) üretir. | A | `brew` |
| [zellij](https://zellij.dev/) | Kullanıcı dostu terminal çalışma alanı / çoğullayıcı. | C | `cargo` |
| [zoxide](https://github.com/ajeetdsouza/zoxide) | Akıllı cd; sık kullanılan dizinlere hızlı atlar. | A | `apt` |

<a id="games"></a>

### Oyunlar

Terminal games and playful diversions.

| App | Description | Trust | Install |
|-----|-------------|:-----:|---------|
| [2048](https://github.com/tiehuis/2048-cli) | 2048 terminal oyunu. | D | `manual` |
| [2048-cli](https://github.com/tiehuis/2048-cli) | Terminalde 2048 oyunu. | A | `apt` |
| [Angband](https://rephial.org/) | Roguelike zindan keşfi. | A | `pacman` |
| [bastet](https://fph.altervista.org/prog/bastet.html) | Terminal Tetris (bastard tetris). | A | `apt` |
| [Brogue CE](https://github.com/tmewett/BrogueCE) | Zarif tasarımlı roguelike zindan oyunu. | D | `manual` |
| [bsdgames](https://github.com/vattam/BSDGames) | Klasik BSD terminal oyunları seti. | A | `pacman` |
| [Cataclysm: DDA](https://cataclysmdda.org/) | Kıyamet sonrası hayatta kalma roguelike oyunu. | A | `pacman` |
| [chess-tui](https://github.com/thomas-mauran/chess-tui) | Terminal satranç arayüzü. | C | `cargo` |
| [cowsay](https://github.com/tnalpgge/rank-amateur-cowsay) | Konuşan inek ASCII sanatı. | A | `pacman` |
| [Dungeon Crawl Stone Soup](https://crawl.develz.org/) | Roguelike macera (crawl). | A | `apt` |
| [fortune](https://www.ibiblio.org/pub/linux/games/amusements/fortune/) | Rastgele özlü sözler. | A | `pacman` |
| [Frotz](https://gitlab.com/DavidGriffith/frotz) | Zork gibi klasik metin macera oyunlarını oynatır. | A | `apt` |
| [gittype](https://github.com/unhappychoice/gittype) | Kendi kodunu yazarak klavye hızını ölçen oyun. | A | `brew` |
| [GNU Chess](https://www.gnu.org/software/chess/) | Terminalde oynanabilen satranç programı. | A | `pacman` |
| [Greed](https://www.catb.org/~esr/greed/) | Sayı yiyen terminal oyunu. | A | `apt` |
| [lolcat](https://github.com/busyloop/lolcat) | Gökkuşağı renkli cat. | A | `pacman` |
| [minesweep](https://github.com/cpcloud/minesweep-rs) | Rust mayın tarlası TUI. | C | `cargo` |
| [moon-buggy](https://github.com/k-takata/moon-buggy) | Ay aracı engel oyunu. | A | `apt` |
| [NetHack](https://www.nethack.org/) | Klasik roguelike zindan oyunu. | A | `apt` |
| [ninvaders](https://ninvaders.sourceforge.net/) | Space Invaders klonu (ncurses). | A | `apt` |
| [nsnake](https://github.com/alexdantas/nSnake) | Terminal yılan oyunu. | A | `apt` |
| [nudoku](https://github.com/jubalh/nudoku) | ncurses tabanlı Sudoku oyunu. | A | `brew` |
| [pacman4console](https://github.com/ebuchman/pacman-console) | Konsol Pac-Man. | A | `apt` |
| [Pokete](https://github.com/lxgr-linux/pokete) | Terminalde yaratık toplama macera oyunu. | D | `manual` |
| [robotfindskitten](https://robotfindskitten.org/) | robotfindskitten zen oyunu. | A | `pacman` |
| [rpg-cli](https://github.com/facundoolano/rpg-cli) | Dosya sistemini zindana çeviren terminal RPG oyunu. | A | `brew` |
| [sl](https://github.com/mtoyoda/sl) | ls yazım hatası için buharlı tren. | A | `pacman` |
| [smassh](https://github.com/kraanzu/smassh) | Terminalde klavye hızı ölçen yazma oyunu. | C | `pipx` |
| [Steam TUI](https://github.com/dmadisetti/steam-tui) | steamcmd için terminal arayüzü. | C | `cargo` |
| [Stockfish](https://stockfishchess.org/) | Güçlü açık kaynak satranç motoru. | A | `apt` |
| [toipe](https://github.com/Samyak2/toipe) | Sade terminal yazma hızı ve doğruluk testi. | C | `cargo` |
| [ttyper](https://github.com/max-niederman/ttyper) | Terminal tabanlı yazma hızı testi. | C | `cargo` |
| [ttysolitaire](https://github.com/mpereira/tty-solitaire) | Terminal solitaire. | A | `pacman` |
| [typespeed](https://typespeed.sourceforge.net/) | Yazma hızı yarışı. | A | `apt` |
| [vitetris](https://www.victornils.net/tetris/) | Klasik terminal Tetris klonu. | A | `apt` |

<a id="screensavers"></a>

### Ekran Koruyucular

ASCII / terminal screensaver animations.

| App | Description | Trust | Install |
|-----|-------------|:-----:|---------|
| [asciimatics](https://github.com/peterbrittain/asciimatics) | ASCII animasyon kütüphanesi demo. | C | `pipx` |
| [asciiquarium](https://robobunny.com/projects/asciiquarium/html/) | ASCII akvaryum ekran koruyucusu. | A | `pacman` |
| [astroterm](https://github.com/da-luce/astroterm) | Terminal için planetaryum / gökyüzü görüntüleyici. | A | `pacman` |
| [cbonsai](https://gitlab.com/jallbrit/cbonsai) | Terminalde büyüyen bonsai ağacı. | A | `brew` |
| [cmatrix](https://github.com/abishekvashok/cmatrix) | Matrix yağmuru ekran efekti. | A | `apt` |
| [genact](https://github.com/svenstaro/genact) | Meşgul görünmek için sahte derleme ve indirme çıktısı üretir. | A | `pacman` |
| [gitlogue](https://github.com/unhappychoice/gitlogue) | Git commit geçmişini terminalde yazılıyormuş gibi canlandırır. | A | `brew` |
| [hollywood](https://github.com/dustinkirkland/hollywood) | Terminali film sahnesindeki 'hacker' ekranına çevirir. | A | `apt` |
| [lavat](https://github.com/AngelJumbo/lavat) | Lava lamba ASCII animasyonu. | D | `manual` |
| [MapSCII](https://github.com/rastapasta/mapscii) | Terminalde gezilebilir ASCII dünya haritası. | C | `npm` |
| [No More Secrets](https://github.com/bartobri/no-more-secrets) | Filmlerdeki şifre çözme efektini metin üzerinde canlandırır. | A | `brew` |
| [nyancat](https://github.com/klange/nyancat) | Nyan Cat terminal animasyonu. | A | `pacman` |
| [pipes.sh](https://github.com/pipeseroni/pipes.sh) | Rastgele boru ekran koruyucusu. | A | `brew` |
| [rusty-rain](https://github.com/cowboy8625/rusty-rain) | Rust Matrix yağmuru. | C | `cargo` |
| [termframe](https://github.com/pamburus/termframe) | Terminal ekran kaydı / çerçeve aracı. | C | `cargo` |
| [terminal-parrot](https://github.com/jmhobbs/terminal-parrot) | Dans eden papağan animasyonu. | D | `manual` |
| [tmatrix](https://github.com/M4444/TMatrix) | Matrix filmindeki kod yağmurunu taklit eder. | D | `manual` |
| [tty-clock](https://github.com/xorg62/tty-clock) | Terminalde dijital saat ekran koruyucusu. | A | `brew` |
| [unimatrix](https://github.com/will8211/unimatrix) | Unicode Matrix yağmuru. | D | `manual` |
| [weatherspect](https://github.com/AnotherFoxGuy/weatherspect) | Hava durumunu canlı ASCII sahnesiyle gösterir. | D | `manual` |

<a id="web"></a>

### Web

Text-mode browsers and web fetch helpers.

| App | Description | Trust | Install |
|-----|-------------|:-----:|---------|
| [Amfora](https://github.com/makew0rld/amfora) | Gemini protokolü için terminal tarayıcısı. | A | `apt` |
| [browsh](https://www.brow.sh/) | Modern web'i terminalde gösteren tarayıcı. | D | `manual` |
| [buku](https://github.com/jarun/buku) | Terminal yer imi yöneticisi. | C | `pipx` |
| [bulletty](https://github.com/CrociDB/bulletty) | Makaleleri Markdown olarak saklayan terminal besleme okuyucu. | A | `pacman` |
| [Carbonyl](https://github.com/fathyb/carbonyl) | Terminalde çalışan Chromium tabanlı tarayıcı. | C | `npm` |
| [castero](https://github.com/xgi/castero) | Terminal podcast istemcisi. | C | `pipx` |
| [chafa](https://hpjansson.org/chafa/) | Terminalde görüntü gösterici (ASCII/ANSI). | A | `apt` |
| [chawan](https://git.sr.ht/~bptato/chawan) | Modern terminal web tarayıcı. | A | `pacman` |
| [circumflex](https://github.com/bensadeh/circumflex) | Hacker News'i terminalde okur (clx). | A | `brew` |
| [darkhttpd](https://github.com/emikulic/darkhttpd) | Tek dosyalık küçük statik web sunucusu. | A | `brew` |
| [ddgr](https://github.com/jarun/ddgr) | DuckDuckGo komut satırı arama aracı. | A | `apt` |
| [eilmeldung](https://github.com/christo-auer/eilmeldung) | Terminal RSS okuyucusu. | C | `cargo` |
| [elinks](https://github.com/rkd77/elinks) | Gelişmiş metin web tarayıcı. | A | `pacman` |
| [hackernews-TUI](https://github.com/aome510/hackernews-TUI) | Hacker News için hızlı, klavyeyle gezilen TUI. | C | `cargo` |
| [HTTrack](https://www.httrack.com/) | Web sitelerini çevrimdışı okumak için indirir. | A | `pacman` |
| [hugo](https://github.com/gohugoio/hugo) | Markdown dosyalarından hızlı statik web sitesi üretir. | A | `brew` |
| [links](https://github.com/twibright-links/links) | Metin web tarayıcı. | A | `pacman` |
| [lychee](https://github.com/lycheeverse/lychee) | Web sitelerinde ve belgelerde kırık bağlantıları bulur. | A | `brew` |
| [Lynx](https://lynx.invisible-island.net/) | Klasik metin kipinde web tarayıcı. | A | `apt` |
| [monolith](https://github.com/Y2Z/monolith) | Web sayfasını tek bir HTML dosyası olarak kaydeder. | A | `pacman` |
| [newsboat](https://newsboat.org/) | RSS/Atom besleme okuyucusu. | A | `brew` |
| [nom](https://github.com/guyfedwards/nom) | Sade RSS akış okuyucu TUI. | D | `manual` |
| [Offpunk](https://offpunk.net/) | Çevrimdışı öncelikli web, Gemini ve Gopher tarayıcısı. | A | `apt` |
| [s](https://github.com/zquestz/s) | Terminalden 100'den fazla sitede arama başlatır. | A | `brew` |
| [serve](https://github.com/vercel/serve) | Bir klasörü tek komutla statik web sunucusu olarak yayınlar. | C | `npm` |
| [so](https://github.com/samtay/so) | Stack Overflow'da terminalden arama yapar. | A | `brew` |
| [tldx](https://github.com/brandonyoungdev/tldx) | Alan adlarının boşta olup olmadığını toplu olarak kontrol eder. | A | `brew` |
| [w3m](https://github.com/tats/w3m) | Metin tabanlı web tarayıcı. | A | `apt` |

<a id="daily"></a>

### Günlük

Everyday utilities and general-purpose CLIs.

| App | Description | Trust | Install |
|-----|-------------|:-----:|---------|
| [arttime](https://github.com/poetaman/arttime) | ASCII sanat + saat/zamanlayıcı. | D | `manual` |
| [asciinema](https://asciinema.org/) | Terminal oturumu kaydı. | A | `pacman` |
| [bc](https://www.gnu.org/software/bc/) | Keyfi hassasiyette hesap makinesi dili. | A | `pacman` |
| [beancount](https://github.com/beancount/beancount) | Düz metin dosyalarıyla çift taraflı muhasebe tutar. | A | `brew` |
| [bluetui](https://github.com/pythops/bluetui) | Bluetooth cihazlarını yönetmek için TUI. | A | `pacman` |
| [bluetuith](https://github.com/darkhz/bluetuith) | Bluetooth yöneticisi TUI. | D | `manual` |
| [borgmatic](https://torsion.org/borgmatic/) | Borg yedeklemelerini yapılandırma dosyasıyla otomatikleştirir. | A | `pacman` |
| [bucklespring](https://github.com/zevv/bucklespring) | Klavyene eski IBM klavye sesi ekler. | A | `apt` |
| [cfonts](https://github.com/dominikwilkowski/cfonts) | Terminalde büyük ve renkli yazılar üretir. | A | `brew` |
| [choose](https://github.com/theryangeary/choose) | İnsan dostu cut/awk alternatifi. | C | `cargo` |
| [clipboard](https://github.com/Slackadays/Clipboard) | Terminalden kopyala, kes ve yapıştır yapan pano yöneticisi. | A | `brew` |
| [clipse](https://github.com/savedra1/clipse) | Terminal arayüzlü pano geçmişi yöneticisi. | D | `manual` |
| [cookcli](https://github.com/cooklang/cookcli) | Cooklang tarif dosyalarını yönetir ve sunar. | A | `brew` |
| [csvlens](https://github.com/YS-L/csvlens) | CSV görüntüleyici TUI. | C | `cargo` |
| [daktilo](https://github.com/orhun/daktilo) | Klavyene daktilo sesi ekler. | A | `brew` |
| [dict](https://sourceforge.net/projects/dict/) | DICTd sözlük istemcisi. | A | `pacman` |
| [diskonaut](https://github.com/imsnif/diskonaut) | Disk alanı terminal haritası. | A | `pacman` |
| [dua](https://github.com/Byron/dua-cli) | Disk kullanım analizcisi (etkileşimli). | A | `pacman` |
| [entr](https://eradman.com/entrproject/) | Dosya değişince komut çalıştır. | A | `pacman` |
| [erdtree](https://github.com/solidiquis/erdtree) | Modern tree + disk kullanımı. | A | `pacman` |
| [espanso](https://espanso.org/) | Kısaltmaları yazarken otomatik metne genişletir. | D | `manual` |
| [exiftool](https://exiftool.org/) | Meta veri okuma/yazma. | A | `pacman` |
| [figlet](https://www.figlet.org/) | ASCII banner üretici. | A | `pacman` |
| [GNU Parallel](https://www.gnu.org/software/parallel/) | İşleri paralel çalıştıran kabuk aracı. | A | `pacman` |
| [GNU units](https://www.gnu.org/software/units/) | Birimler arasında dönüşüm yapar. | A | `apt` |
| [hledger](https://hledger.org/) | Hafif muhasebe (Haskell ledger). | A | `pacman` |
| [ImageMagick](https://imagemagick.org/) | Görüntü dönüştürme (magick/convert). | A | `pacman` |
| [img2txt](https://caca.zoy.org/) | Görüntüyü ASCII'ye çevir (libcaca). | A | `pacman` |
| [impala](https://github.com/pythops/impala) | Wi-Fi TUI (iwd). | A | `pacman` |
| [jq](https://github.com/jqlang/jq) | JSON sorgulama ve biçimlendirme aracı. | A | `apt` |
| [jrnl](https://jrnl.sh/) | Komut satırı günlük/journal. | C | `pipx` |
| [kalker](https://github.com/PaddiM8/kalker) | Matematik sözdizimli bilimsel hesap makinesi. | C | `cargo` |
| [Kopia](https://kopia.io/) | Hızlı, şifreli ve tekilleştirmeli yedekleme. | A | `brew` |
| [ledger](https://www.ledger-cli.org/) | Çift taraflı muhasebe CLI. | A | `pacman` |
| [lnav](https://lnav.org/) | Gelişmiş günlük dosyası görüntüleyici. | A | `pacman` |
| [mdcat](https://github.com/swsnr/mdcat) | Markdown dosyalarını terminalde biçimli gösterir. | A | `brew` |
| [mediainfo](https://mediaarea.net/MediaInfo) | Medya dosyası teknik bilgisi. | A | `pacman` |
| [miller](https://miller.readthedocs.io/) | İsim indeksli CSV/JSON/veri işleme (mlr). | A | `pacman` |
| [mop](https://github.com/mop-tracker/mop) | Borsa verilerini terminalde canlı izler. | D | `manual` |
| [moreutils](https://joeyh.name/code/moreutils/) | Unix araç kutusu (sponge, ts, parallel...). | A | `pacman` |
| [multitail](https://www.vanheusden.com/multitail/) | Çoklu günlük kuyruğu. | A | `apt` |
| [nb](https://xwmx.github.io/nb/) | Terminal not defteri ve bilgi tabanı. | A | `brew` |
| [netscanner](https://github.com/Chleba/netscanner) | Ağ tarama TUI. | C | `cargo` |
| [numbat](https://github.com/sharkdp/numbat) | Birim destekli bilimsel hesap makinesi ve dili. | A | `brew` |
| [pandoc](https://pandoc.org/) | Evrensel belge dönüştürücü. | A | `apt` |
| [pdftotext](https://poppler.freedesktop.org/) | PDF araçları (poppler). | A | `pacman` |
| [progress](https://github.com/Xfennec/progress) | cp/mv/dd ilerleme durumu (eski ad: cv). | A | `pacman` |
| [pueue](https://github.com/Nukesor/pueue) | Uzun komutları kuyruğa alıp arka planda yönetir. | A | `pacman` |
| [pv](https://www.ivarch.com/programs/pv.shtml) | Pipe Viewer — boru hattı ilerlemesi. | A | `pacman` |
| [Qalculate! (qalc)](https://qalculate.github.io/) | Birim ve para birimi dönüşümlü güçlü hesap makinesi. | A | `pacman` |
| [qpdf](https://github.com/qpdf/qpdf) | PDF dönüştürme ve onarım. | A | `pacman` |
| [qsv](https://github.com/dathere/qsv) | CSV/tabular veri işleme araç seti (xsv çatalı). | A | `pacman` |
| [remind](https://dianne.skoll.ca/projects/remind/) | Gelişmiş takvim ve alarm / hatırlatma programı. | A | `pacman` |
| [rsync](https://rsync.samba.org/) | Hızlı dosya senkronizasyon ve yedekleme aracı. | A | `apt` |
| [rustic](https://rustic.cli.rs/) | restic uyumlu, Rust ile yazılmış yedekleme aracı. | A | `brew` |
| [sc-im](https://github.com/andmarti1424/sc-im) | Terminal elektronik tablo (sc iyileştirmesi). | D | `manual` |
| [sd](https://github.com/chmln/sd) | Sezgisel find & replace; sed alternatifi. | C | `cargo` |
| [skate](https://github.com/charmbracelet/skate) | Kişisel anahtar-değer deposu (Charm). | A | `pacman` |
| [sox](https://sourceforge.net/projects/sox/) | Ses işleme İsviçre çakısı. | A | `pacman` |
| [tabiew](https://github.com/shshemi/tabiew) | CSV dosyalarını görüntülemek ve sorgulamak için hafif TUI. | A | `pacman` |
| [taskell](https://github.com/smallhadroncollider/taskell) | Terminal içinde Kanban panosu. | D | `manual` |
| [taskwarrior](https://taskwarrior.org/) | Güçlü görev yöneticisi (task). | A | `pacman` |
| [tickrs](https://github.com/tarkah/tickrs) | Borsa ticker TUI. | C | `cargo` |
| [timew](https://timewarrior.net/) | Zaman takibi (Timewarrior). | A | `pacman` |
| [tldr](https://github.com/tldr-pages/tldr) | Komutların kısa ve örnekli kullanım özetlerini gösterir. | A | `apt` |
| [todo.sh](https://github.com/todotxt/todo.txt-cli) | todo.txt basit görev listesi. | A | `brew` |
| [toilet](https://github.com/cacalabs/toilet) | Renkli ASCII banner (figlet benzeri). | A | `pacman` |
| [trans](https://github.com/soimort/translate-shell) | Google Translate CLI (translate-shell). | A | `pacman` |
| [tree](https://oldmanprogrammer.net/source.php?dir=projects/tree) | Dizin yapısını ağaç olarak listeler. | A | `apt` |
| [tty-share](https://tty-share.com/) | Terminal oturumunu tarayıcı üzerinden paylaşır. | A | `brew` |
| [ttygif](https://github.com/icholy/ttygif) | ttyrec → GIF dönüştürücü. | A | `brew` |
| [tz](https://github.com/oz/tz) | Birden çok saat dilimini yan yana gösterir. | A | `brew` |
| [unzip](https://infozip.sourceforge.net/UnZip.html) | ZIP arşivlerini açma aracı. | A | `apt` |
| [vhs](https://github.com/charmbracelet/vhs) | Charmbracelet terminal GIF kaydı. | A | `pacman` |
| [VisiData](https://www.visidata.org/) | Tablo verisi keşif TUI (vd). | A | `pacman` |
| [watson](https://github.com/TailorDev/Watson) | Zarif zaman takip CLI. | C | `pipx` |
| [weathr](https://github.com/Veirt/weathr) | Hava durumunu ASCII animasyonla gösterir. | C | `cargo` |
| [wego](https://github.com/schachmat/wego) | Terminalde grafikli hava durumu. | A | `brew` |
| [when](https://github.com/bcg/when) | Basit komut satırı kişisel takvim aracı. | A | `pacman` |
| [wordgrinder](https://cowlark.com/wordgrinder/) | Terminal kelime işlemci. | A | `apt` |
| [xsv](https://github.com/BurntSushi/xsv) | Hızlı CSV komut satırı araç seti. | C | `cargo` |
| [yank](https://github.com/mptre/yank) | Terminal çıktısından seçtiğin parçayı panoya kopyalar. | A | `brew` |
| [yq](https://github.com/mikefarah/yq) | YAML, JSON ve TOML sorgulama ve dönüştürme aracı. | A | `brew` |
| [zk](https://github.com/zk-org/zk) | Zettelkasten not CLI. | A | `pacman` |

<a id="cloud"></a>

### Bulut ve Altyapı

Cloud provider CLIs, infrastructure as code, GitOps, and load testing.

| App | Description | Trust | Install |
|-----|-------------|:-----:|---------|
| [Ansible](https://www.ansible.com/) | SSH üzerinden çok sayıda sunucuyu otomatik yapılandırır. | A | `pacman` |
| [ansible-lint](https://github.com/ansible/ansible-lint) | Ansible playbook'larını kontrol edip hataları gösterir. | A | `pacman` |
| [Argo CD CLI](https://argo-cd.readthedocs.io/) | Kubernetes için GitOps yayınlarını yönetir. | A | `pacman` |
| [AWS CLI](https://aws.amazon.com/cli/) | Amazon Web Services hizmetlerini terminalden yönetir. | A | `pacman` |
| [aws-vault](https://github.com/99designs/aws-vault) | AWS kimlik bilgilerini işletim sistemi anahtarlığında saklar. | A | `brew` |
| [Azure CLI](https://learn.microsoft.com/cli/azure/) | Microsoft Azure kaynaklarını terminalden yönetir. | A | `pacman` |
| [cloudflared](https://github.com/cloudflare/cloudflared) | Cloudflare Tunnel ile yerel servisi internete güvenle açar. | A | `pacman` |
| [doctl](https://github.com/digitalocean/doctl) | DigitalOcean sunucu ve servislerini yöneten resmî CLI. | A | `brew` |
| [eks-node-viewer](https://github.com/awslabs/eks-node-viewer) | EKS kümesindeki düğümlerin kullanımını görselleştirir. | D | `manual` |
| [eksctl](https://eksctl.io/) | Amazon EKS Kubernetes kümelerini tek komutla kurar. | A | `brew` |
| [Flux CLI](https://fluxcd.io/) | Kubernetes kümelerini Git deposundan eşitler (GitOps). | A | `brew` |
| [flyctl](https://fly.io/docs/flyctl/) | Fly.io üzerinde uygulama yayınlama ve yönetme aracı. | A | `brew` |
| [Google Cloud CLI](https://cloud.google.com/sdk/docs/install) | Google Cloud kaynaklarını terminalden yönetir. | D | `manual` |
| [hcloud](https://github.com/hetznercloud/cli) | Hetzner Cloud sunucularını terminalden yönetir. | A | `brew` |
| [Infracost](https://www.infracost.io/) | Terraform değişikliklerinin bulut maliyetini önceden hesaplar. | A | `brew` |
| [k6](https://k6.io/) | JavaScript ile yazılan yük ve performans testleri çalıştırır. | A | `brew` |
| [krew](https://github.com/kubernetes-sigs/krew) | kubectl eklentilerini bulup kuran eklenti yöneticisi. | A | `brew` |
| [kubefwd](https://github.com/txn2/kubefwd) | Kubernetes servislerini toplu olarak yerel makineye yönlendirir. | A | `brew` |
| [kubeseal](https://github.com/bitnami-labs/sealed-secrets) | Kubernetes gizli bilgilerini Git'e güvenle koyulacak şekilde şifreler. | A | `brew` |
| [Linode CLI](https://github.com/linode/linode-cli) | Akamai / Linode bulut kaynaklarını yöneten resmî CLI. | C | `pipx` |
| [LocalStack](https://localstack.cloud/) | AWS servislerini yerelde taklit ederek test etmeyi sağlar. | A | `brew` |
| [Netlify CLI](https://docs.netlify.com/cli/get-started/) | Netlify sitelerini terminalden oluşturur ve yayınlar. | C | `npm` |
| [OpenTofu](https://opentofu.org/) | Terraform'un açık kaynak devamı; altyapıyı kodla yönetir. | A | `pacman` |
| [ops](https://github.com/nanovms/ops) | Uygulamaları unikernel olarak derleyip çalıştırır. | D | `manual` |
| [Packer](https://www.packer.io/) | Aynı yapılandırmadan sanal makine ve bulut imajları üretir. | A | `pacman` |
| [Pulumi](https://www.pulumi.com/) | Altyapıyı gerçek programlama dilleriyle tanımlar. | A | `pacman` |
| [s3cmd](https://s3tools.org/s3cmd) | S3 uyumlu depolamaya dosya yükler, indirir, eşitler. | A | `pacman` |
| [s5cmd](https://github.com/peak/s5cmd) | S3 ile çok hızlı, paralel dosya aktarımı yapar. | A | `brew` |
| [Terraform](https://www.terraform.io/) | Altyapıyı kodla tanımlayıp kurar (IaC). | A | `pacman` |
| [terraform-docs](https://terraform-docs.io/) | Terraform modüllerinden otomatik belge üretir. | A | `brew` |
| [Terragrunt](https://terragrunt.gruntwork.io/) | Terraform/OpenTofu yapılandırmalarını tekrar etmeden düzenler. | A | `pacman` |
| [TFLint](https://github.com/terraform-linters/tflint) | Terraform dosyalarındaki hataları ve kötü kullanımları bulur. | D | `manual` |
| [Vagrant](https://www.vagrantup.com/) | Geliştirme için tekrarlanabilir sanal makineler kurar. | D | `manual` |
| [Vegeta](https://github.com/tsenart/vegeta) | Sabit hızda HTTP yük testi yapar. | A | `brew` |
| [Velero](https://velero.io/) | Kubernetes kümelerini yedekler ve geri yükler. | A | `brew` |
| [Vercel CLI](https://vercel.com/docs/cli) | Web projelerini Vercel'e terminalden yayınlar. | C | `npm` |
| [Wrangler](https://developers.cloudflare.com/workers/wrangler/) | Cloudflare Workers projelerini geliştirme ve yayınlama aracı. | C | `npm` |

<a id="shells"></a>

### Kabuk ve İstem

Shells, prompts, completions, and terminal session launchers.

| App | Description | Trust | Install |
|-----|-------------|:-----:|---------|
| [Bash](https://www.gnu.org/software/bash/) | Çoğu Linux dağıtımında varsayılan kabuk. | A | `pacman` |
| [byobu](https://github.com/dustinkirkland/byobu) | tmux veya screen üzerine kolaylıklar ekleyen terminal çoklayıcı. | A | `brew` |
| [carapace](https://carapace.sh/) | Yüzlerce komut için kabuklar arası otomatik tamamlama. | A | `brew` |
| [dash](https://git.kernel.org/pub/scm/utils/dash/dash.git/) | Hızlı ve küçük POSIX kabuğu; betik çalıştırmak için ideal. | A | `pacman` |
| [desktop-tui](https://github.com/Julien-cpsn/desktop-tui) | Grafik gerektirmeyen terminal masaüstü ortamı. | C | `cargo` |
| [dune](https://github.com/adam-mcdaniel/dune) | Rust ile yazılmış eğlenceli bir kabuk. | C | `cargo` |
| [Elvish](https://elv.sh/) | Yapısal veri boruları olan ifade gücü yüksek kabuk. | A | `pacman` |
| [fish](https://fishshell.com/) | Kutudan çıktığı gibi öneri ve renk sunan kullanıcı dostu kabuk. | A | `pacman` |
| [hishtory](https://github.com/ddworken/hishtory) | Kabuk geçmişini bağlamıyla kaydeder, arar ve cihazlar arasında eşitler. | A | `brew` |
| [HSTR](https://github.com/dvorka/hstr) | Kabuk geçmişinde kolay arama ve tekrar çalıştırma. | A | `apt` |
| [inshellisense](https://github.com/microsoft/inshellisense) | Kabukta IDE benzeri komut tamamlama önerileri gösterir. | A | `brew` |
| [IntelliShell](https://github.com/lasantosr/intelli-shell) | Kabukta komut önerileri ve şablonlarıyla yardımcı olur. | A | `brew` |
| [murex](https://github.com/lmorg/murex) | Yapısal veriyi anlayan akıllı bir kabuk. | A | `brew` |
| [Nushell](https://www.nushell.sh/) | Çıktıları tablo olarak işleyen modern kabuk. | A | `pacman` |
| [Oh My Posh](https://ohmyposh.dev/) | Her kabuk için temalı, bilgi dolu istem (prompt). | A | `brew` |
| [Oils (OSH/YSH)](https://oils.pub/) | Bash uyumlu OSH ve yeni YSH dilini sunan kabuk. | A | `brew` |
| [pet](https://github.com/knqyf263/pet) | Sık kullandığın komutları kaydeden ve arayan parça yöneticisi. | A | `brew` |
| [sesh](https://github.com/joshmedeski/sesh) | tmux oturumları arasında akıllıca geçiş yapar. | A | `brew` |
| [smenu](https://github.com/p-gen/smenu) | Betiklerde kullanılabilecek etkileşimli terminal menüsü oluşturur. | A | `brew` |
| [tcsh](https://www.tcsh.org/) | C kabuğunun geliştirilmiş sürümü. | A | `pacman` |
| [tmate](https://github.com/tmate-io/tmate) | Terminal oturumunu anında başkalarıyla paylaşır. | A | `brew` |
| [tmuxinator](https://github.com/tmuxinator/tmuxinator) | Hazır tmux oturum düzenlerini tek komutla açar. | A | `apt` |
| [tmuxp](https://tmuxp.git-pull.com/) | tmux oturumlarını YAML/JSON dosyalarından kurar. | A | `pacman` |
| [twin](https://github.com/cosmos72/twin) | Metin modunda pencere ortamı ve terminal çoklayıcı. | A | `apt` |
| [vtm](https://github.com/directvt/vtm) | Metin tabanlı masaüstü ortamı; pencereler terminal içinde açılır. | D | `manual` |
| [xonsh](https://xon.sh/) | Python ile kabuk komutlarını birleştiren kabuk. | A | `pacman` |
| [yash](https://magicant.github.io/yash/) | POSIX'e sıkı uyan, satır düzenlemeli kabuk. | A | `apt` |
| [Zsh](https://www.zsh.org/) | Gelişmiş tamamlama ve eklentileriyle güçlü etkileşimli kabuk. | A | `pacman` |

<a id="packages"></a>

### Paket ve Sürüm

Package manager helpers, language runtimes, and version managers.

| App | Description | Trust | Install |
|-----|-------------|:-----:|---------|
| [asdf](https://asdf-vm.com/) | Tek araçla birçok dilin sürümünü yönetir. | A | `brew` |
| [Bun](https://bun.sh/) | Hızlı JavaScript çalışma ortamı, paket yöneticisi ve test aracı. | C | `npm` |
| [cargo-binstall](https://github.com/cargo-bins/cargo-binstall) | Rust araçlarını derlemeden hazır ikiliyle kurar. | A | `brew` |
| [Deno](https://deno.com/) | Güvenli varsayılanlarla JavaScript/TypeScript çalışma ortamı. | A | `pacman` |
| [Devbox](https://www.jetify.com/devbox) | Nix tabanlı, proje başına yalıtılmış geliştirme ortamı. | D | `manual` |
| [eget](https://github.com/zyedidia/eget) | GitHub sürümlerinden hazır ikili dosyaları kolayca indirir. | A | `brew` |
| [Flatpak](https://flatpak.org/) | Dağıtımdan bağımsız, yalıtılmış uygulama kurulumu. | A | `pacman` |
| [fnm](https://github.com/Schniz/fnm) | Hızlı Node.js sürüm yöneticisi. | A | `brew` |
| [Go](https://go.dev/) | Go programlama dili derleyicisi ve araçları. | A | `pacman` |
| [Hatch](https://hatch.pypa.io/) | Python projeleri için ortam ve yayın yöneticisi. | A | `brew` |
| [Home Manager](https://github.com/nix-community/home-manager) | Kullanıcı ortamını Nix ile tanımlayıp yönetir. | D | `manual` |
| [Nala](https://gitlab.com/volian/nala) | apt için daha okunaklı ve paralel indiren arayüz. | A | `apt` |
| [Nix](https://nixos.org/) | Tekrarlanabilir, geri alınabilir paket yöneticisi. | A | `pacman` |
| [Node.js](https://nodejs.org/) | JavaScript çalışma ortamı (node ve npm). | A | `pacman` |
| [pacseek](https://github.com/moson-mo/pacseek) | Arch ve AUR paketlerini arayıp kuran TUI. | D | `manual` |
| [paru](https://github.com/Morganamilo/paru) | AUR yardımcısı; AUR ve resmî paketleri birlikte kurar (Arch). | D | `manual` |
| [PDM](https://pdm-project.org/) | Modern Python paket ve proje yöneticisi. | A | `brew` |
| [pipx](https://pipx.pypa.io/) | Python komut satırı araçlarını yalıtılmış ortamlara kurar. | A | `pacman` |
| [pkgx](https://pkgx.sh/) | Araçları kurmadan anında çalıştıran paket yöneticisi. | A | `brew` |
| [pnpm](https://pnpm.io/) | Disk dostu ve hızlı Node.js paket yöneticisi. | A | `pacman` |
| [Poetry](https://python-poetry.org/) | Python projelerinde bağımlılık ve paketleme yönetimi. | A | `pacman` |
| [pyenv](https://github.com/pyenv/pyenv) | Birden çok Python sürümünü yan yana kurar. | A | `pacman` |
| [rbenv](https://github.com/rbenv/rbenv) | Ruby sürümlerini proje başına yönetir. | A | `apt` |
| [rustup](https://rustup.rs/) | Rust derleyici sürümlerini kurar ve yönetir. | A | `pacman` |
| [snap](https://snapcraft.io/) | Canonical'ın Snap paketlerini kuran sistem servisi. | A | `apt` |
| [Topgrade](https://github.com/topgrade-rs/topgrade) | Sistemdeki tüm paket yöneticilerini tek komutla günceller. | A | `brew` |
| [Volta](https://volta.sh/) | Proje başına Node.js ve araç sürümlerini sabitler. | A | `brew` |
| [Yarn](https://yarnpkg.com/) | Node.js paket yöneticisi. | A | `pacman` |
| [yay](https://github.com/Jguer/yay) | Popüler AUR yardımcısı (Arch). | D | `manual` |
