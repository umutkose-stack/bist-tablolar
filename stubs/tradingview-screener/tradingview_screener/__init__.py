"""Yer tutucu: gerçek tradingview-screener paketi kurulamadığında borsapy'nin açılabilmesi için.

Kullanılmaya çalışılırsa hata verir; fetch_data.build_sector_map bu hatayı yakalar ve
sektörleri önceki veriden (data/summary.json) alır.
"""

STUB = True


class _Unavailable:
    def __init__(self, *args, **kwargs):
        raise RuntimeError("tradingview-screener kurulu değil (yer tutucu paket)")


Query = _Unavailable
col = _Unavailable
