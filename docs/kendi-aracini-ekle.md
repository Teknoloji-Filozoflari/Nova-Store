# Kendi aracını Nova Mağaza'ya ekle

Yazdığın ya da sevdiğin bir terminal aracını Nova Mağaza'ya eklemenin iki yolu var.

## Yol 1: Öneri formu (kod yazmadan)

1. [Araç öner](https://github.com/Teknoloji-Filozoflari/Nova-Store/issues/new?template=arac-oner.yml) formunu aç.
2. Aracın adını, adresini, kısa açıklamasını ve nasıl kurulduğunu yaz.
3. Gönder. Bir bakımcı kaydı hazırlayıp mağazaya ekler.

## Yol 2: Kaydı kendin hazırla (pull request)

Gerekenler: `git` ve `python3`.

```bash
git clone https://github.com/Teknoloji-Filozoflari/Nova-Store
cd Nova-Store
python3 -m pip install -r requirements-dev.txt
python3 scripts/new_app.py
```

`new_app.py` birkaç soru sorar ve `apps/<kategori>/<kimlik>.toml` dosyasını yazar:

| Soru | Örnek | Not |
|------|-------|-----|
| Kimlik | `mytool` | Küçük harf, rakam, `-`, `_`, `.` |
| Görünen ad | `MyTool` | |
| Kısa açıklama | `Dosyaları hızlıca listeler.` | Tek cümle, Türkçe |
| Kategori | `files` | `metadata/categories.toml` içindeki kimliklerden biri |
| Proje adresi | `https://github.com/me/mytool` | `https://` ile başlamalı |
| Lisans | `MIT` | SPDX kimliği |
| Komut | `mytool` | Terminalde aracı çalıştıran ad; Nova kurulu mu diye buna bakar |
| Kurulum yöntemi | `cargo` | `pacman`, `apt`, `dnf`, `brew`, `cargo`, `pipx`, `uv`, `npm` veya `manual` |
| Paket adı | `mytool` | Seçilen paket yöneticisindeki ad |

Başka kurulum yolları da varsa ekle, Nova kullanıcının sistemine uyanı seçer:

```bash
python3 scripts/new_app.py --also brew=mytool --also nix=mytool --also apt=mytool
```

Sonra kontrol et ve gönder:

```bash
python3 scripts/validate_catalog.py   # kayıt kurallara uyuyor mu
python3 scripts/build_catalog.py      # metadata/catalog.json
python3 scripts/build_readme.py       # README listesi
git checkout -b arac/mytool
git add apps metadata README.md
git commit -m "Add mytool"
git push -u origin arac/mytool
```

GitHub'da pull request aç. CI şunları kontrol eder:

- Kayıt şemaya uyuyor mu, kimlik benzersiz mi, lisans geçerli mi.
- Paket adları gerçekten var mı (Arch, Ubuntu, Fedora, Homebrew, nixpkgs listelerinde).

## Güven sınıfları

Nova her aracın yanında nereden geldiğini gösterir:

| Sınıf | Anlamı |
|-------|--------|
| **A** | Dağıtımın resmî deposu ya da Homebrew (`pacman`, `apt`, `dnf`, `brew`) |
| **B** | Projenin kendi imzalı ikili dosyası |
| **C** | Dil paket deposu (`cargo`, `pipx`, `uv`, `npm`); `risk_note` gerekir |
| **D** | Nova kurmaz, yalnızca talimat gösterir (`manual`) |

`new_app.py` sınıfı ve yetkiyi kurulum yöntemine göre kendisi yazar.

## Kurallar

- `curl … | sh` gibi kabuk betikleriyle kurulum kabul edilmez. Böyle bir araç `manual` olarak eklenir.
- Açıklama kısa ve Türkçe olmalı.
- Araç Linux'ta çalışmalı.
- Profil eklemek istersen `metadata/profiles.toml` dosyasına yeni bir `[[profiles]]` bloğu yaz.
