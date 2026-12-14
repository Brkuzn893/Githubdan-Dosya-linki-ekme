import config


def link_bul(isim):
    """Dosya adına karşılık gelen linki döndürür, yoksa None."""
    aranan = isim.strip().lower()
    for ad, link in config.DOSYALAR.items():
        if ad.lower() == aranan:
            return link
    return None


def dosya_listesi():
    return ", ".join(config.DOSYALAR)
