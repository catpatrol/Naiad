#!/usr/bin/env python
"""TIER-C14 · PART A — the class table, written by the builder BEFORE any signal.

One line per ticker: TICKER | class | the underlying's plain name.  A line keyed `board:TICKER` overrides
the plain ticker for that board.  Two markets with the same plain name track the same underlying.
Classes: crypto · stock · index-or-fund · commodity · currency · rates · no-outside-price · unsure.
Sources: the deployers' own descriptions (perpAnnotation, kept in the snapshot's census folder) for the
live markets; the ticker's ordinary meaning for delisted ones.  A fund share — leveraged and inverse
funds included — is `index-or-fund` and is its own underlying (it has its own quoted price).
A ticker absent from this table is `unsure`.
"""
TABLE = """
# ── equity indices, exchange-traded funds, baskets with an outside price
XYZ100|index-or-fund|Nasdaq-100 index
USA100|index-or-fund|Nasdaq-100 index
USTECH|index-or-fund|Nasdaq-100 index
SP500|index-or-fund|S&P 500 index
USA500|index-or-fund|S&P 500 index
US500|index-or-fund|S&P 500 index
SMALL2000|index-or-fund|Russell 2000 index
JP225|index-or-fund|Nikkei 225 index
JPN225|index-or-fund|Nikkei 225 index
KR200|index-or-fund|KOSPI 200 index
NIFTY|index-or-fund|NIFTY 50 index
IBOV|index-or-fund|Bovespa index
H100|index-or-fund|Hang Seng China Enterprises index (not established from a description)
DXY|index-or-fund|US dollar index
VIX|index-or-fund|Cboe volatility index
VOL|index-or-fund|a volatility index (delisted; not established)
VXX|index-or-fund|iPath S&P 500 VIX short-term futures note
SOXL|index-or-fund|Direxion Daily Semiconductor Bull 3X fund
SOXS|index-or-fund|Direxion Daily Semiconductor Bear 3X fund
TQQQ|index-or-fund|ProShares UltraPro QQQ fund
KORU|index-or-fund|Direxion Daily MSCI South Korea Bull 3X fund
MUU|index-or-fund|Direxion Daily MU Bull 2X fund
SNXX|index-or-fund|Tradr 2X Long SNDK Daily fund
NVDL|index-or-fund|GraniteShares 2x Long NVDA Daily fund
SMH|index-or-fund|VanEck Semiconductor fund
DRAM|index-or-fund|Roundhill Memory fund
LYTE|index-or-fund|Roundhill Photonics & Optics fund
NCLD|index-or-fund|Roundhill Neocloud fund
MAGS|index-or-fund|Roundhill Magnificent Seven fund
EWY|index-or-fund|iShares MSCI South Korea fund
EWJ|index-or-fund|iShares MSCI Japan fund
EWT|index-or-fund|iShares MSCI Taiwan fund
EWZ|index-or-fund|iShares MSCI Brazil fund
XLE|index-or-fund|Energy Select Sector SPDR fund
XBI|index-or-fund|SPDR S&P Biotech fund
KRE|index-or-fund|SPDR S&P Regional Banking fund
KSTR|index-or-fund|KraneShares STAR 50 fund
KWEB|index-or-fund|KraneShares CSI China Internet fund
URNM|index-or-fund|Sprott Uranium Miners fund
IGV|index-or-fund|iShares Expanded Tech-Software fund
GDX|index-or-fund|VanEck Gold Miners fund
TLT|index-or-fund|iShares 20+ Year Treasury Bond fund
BOT|index-or-fund|RoboStrategy closed-end fund
# ── stocks
NVDA|stock|NVIDIA
TSLA|stock|Tesla
AAPL|stock|Apple
MSFT|stock|Microsoft
GOOGL|stock|Alphabet
AMZN|stock|Amazon
META|stock|Meta Platforms
NFLX|stock|Netflix
AMD|stock|Advanced Micro Devices
INTC|stock|Intel
MU|stock|Micron Technology
AVGO|stock|Broadcom
TSM|stock|Taiwan Semiconductor (ADS)
ASML|stock|ASML
ARM|stock|Arm Holdings
QCOM|stock|Qualcomm
AMAT|stock|Applied Materials
LRCX|stock|Lam Research
MRVL|stock|Marvell Technology
SMCI|stock|Super Micro Computer
DELL|stock|Dell Technologies
IBM|stock|IBM
ORCL|stock|Oracle
NOW|stock|ServiceNow
SNOW|stock|Snowflake
CRWD|stock|CrowdStrike
PANW|stock|Palo Alto Networks
NET|stock|Cloudflare
PLTR|stock|Palantir
COIN|stock|Coinbase
HOOD|stock|Robinhood
MSTR|stock|Strategy (MicroStrategy)
STRC|stock|Strategy Stretch preferred stock
CRCL|stock|Circle Internet Group
BMNR|stock|BitMine Immersion Technologies
PURRDAT|stock|Hyperliquid Strategies
IREN|stock|IREN
WULF|stock|TeraWulf
CIFR|stock|Cipher Mining
NBIS|stock|Nebius Group
CRWV|stock|CoreWeave
SNDK|stock|Sandisk
WDC|stock|Western Digital
STX|stock|Seagate Technology
LITE|stock|Lumentum
COHR|stock|Coherent
AAOI|stock|Applied Optoelectronics
GLW|stock|Corning
CIEN|stock|Ciena
CRDO|stock|Credo Technology
TER|stock|Teradyne
VST|stock|Vistra
GEV|stock|GE Vernova
BE|stock|Bloom Energy
USAR|stock|USA Rare Earth
RKLB|stock|Rocket Lab
RIVN|stock|Rivian
GME|stock|GameStop
BB|stock|BlackBerry
HIMS|stock|Hims & Hers Health
LLY|stock|Eli Lilly
MRNA|stock|Moderna
TWST|stock|Twist Bioscience
COST|stock|Costco
EBAY|stock|eBay
MELI|stock|MercadoLibre
BABA|stock|Alibaba (ADS)
RDDT|stock|Reddit
RBLX|stock|Roblox
TTWO|stock|Take-Two Interactive
DKNG|stock|DraftKings
SNAP|stock|Snap
ZM|stock|Zoom Communications
U|stock|Unity Software
APP|stock|AppLovin
ACN|stock|Accenture
ICE|stock|Intercontinental Exchange
BX|stock|Blackstone
NU|stock|Nu Holdings
SOFI|stock|SoFi Technologies
CVX|stock|Chevron
NOK|stock|Nokia (ADS)
UMC|stock|United Microelectronics (ADS)
BA|stock|Boeing
LMT|stock|Lockheed Martin
RTX|stock|RTX
IONQ|stock|IonQ
GPRO|stock|GoPro
QNT|stock|Quantinuum
BIRD|stock|Smartbird
SHAZ|stock|SharonAI
CBRS|stock|Cerebras Systems
SPCX|stock|SpaceX (listed)
ANT|stock|Anthropic (listed)
ANTH|stock|Anthropic (listed)
SKHX|stock|SK hynix
SKHY|stock|SK hynix
SMSN|stock|Samsung Electronics
HYUNDAI|stock|Hyundai Motor
NAVER|stock|Naver
KIOXIA|stock|Kioxia
SOFTBANK|stock|SoftBank Group
IBIDEN|stock|Ibiden
ADVANTEST|stock|Advantest
TENCENT|stock|Tencent
TCNT|stock|Tencent
XIAOMI|stock|Xiaomi
MINIMAX|stock|MiniMax Group
ZHIPU|stock|Zhipu (Knowledge Atlas Technology)
SHEIN|stock|SHEIN
UNITREE|stock|Unitree (Yushu Technology)
GIGADEV|stock|GigaDevice Semiconductor
CXMT|stock|CXMT
CAMBRICON|stock|Cambricon Technologies
AMEC|stock|Advanced Micro-Fabrication Equipment
INNOLIGHT|stock|Zhongji Innolight
CATL|stock|CATL
YMTC|unsure|Yangtze Memory (delisted here; whether it had a quoted share is not established)
RELIANCE|stock|Reliance Industries
JIO|stock|Jio Platforms
CAR|stock|Avis Budget Group (delisted here; not established from a description)
# ── commodities
GOLD|commodity|gold
SILVER|commodity|silver
PLATINUM|commodity|platinum
PALLADIUM|commodity|palladium
COPPER|commodity|copper
ALUMINIUM|commodity|aluminium
URANIUM|commodity|uranium
CL|commodity|WTI crude oil
OIL|commodity|WTI crude oil
USOIL|commodity|WTI crude oil
WTI|commodity|WTI crude oil
BRENTOIL|commodity|Brent crude oil
NATGAS|commodity|US natural gas
GAS|commodity|US natural gas
TTF|commodity|Dutch TTF natural gas
HO|commodity|New York Harbor diesel
WHEAT|commodity|wheat
CORN|commodity|corn
SOY|commodity|soybeans
# ── currencies
EUR|currency|euro against the US dollar
GBP|currency|pound sterling against the US dollar
JPY|currency|US dollar against the yen
KRW|currency|US dollar against the won
# ── rates
10Y|rates|US 10-year Treasury yield
2Y|rates|US 2-year Treasury yield
30Y|rates|US 30-year Treasury yield
USBOND|rates|US Treasury bonds (delisted here; not established from a description)
# ── no outside price: pre-listing companies, invented indices and baskets, prediction-market operators
OPENAI|no-outside-price|OpenAI (private; implied valuation)
OAI|no-outside-price|OpenAI (private; implied valuation)
ANDURIL|no-outside-price|Anduril (private; implied valuation)
ANTHROPIC|no-outside-price|Anthropic (pre-listing valuation market, delisted)
SPACEX|no-outside-price|SpaceX (pre-listing valuation market, delisted)
STRIPE|no-outside-price|Stripe (private; no description published)
RAMP|no-outside-price|Ramp (private; no description published)
KALSHI|no-outside-price|Kalshi (private; no description published)
POLY|no-outside-price|Polymarket (private; no description published)
KRAKEN|no-outside-price|Kraken (no description published)
DEEPSEEK|no-outside-price|DeepSeek (private)
OURA|no-outside-price|Oura (private)
MOONSHOT|no-outside-price|Moonshot AI (private)
SBE|unsure|not established
PRL|crypto|PRL token (the deployer's category; no description published)
MAG7|no-outside-price|Ventuals' own Magnificent-7 basket
SEMIS|no-outside-price|Ventuals' own semiconductor basket
ROBOT|no-outside-price|Ventuals' own robotics basket
NUCLEAR|no-outside-price|Ventuals' own nuclear basket
INFOTECH|no-outside-price|Ventuals' own information-technology basket
ENERGY|no-outside-price|Ventuals' own energy basket
DEFENSE|no-outside-price|Ventuals' own defence basket
BIOTECH|no-outside-price|Ventuals' own biotech basket
GOLDJM|no-outside-price|Ventuals' own junior gold miners basket
SILVERJM|no-outside-price|Ventuals' own junior silver miners basket
SEMI|no-outside-price|Kinetiq's own semiconductor basket
USENERGY|no-outside-price|Kinetiq's own US energy basket
GLDMINE|no-outside-price|Kinetiq's own gold miners basket
BVIV|no-outside-price|a bitcoin implied-volatility index
VAR|no-outside-price|VAR token before it exists (pre-launch market)
BTCD|no-outside-price|bitcoin dominance
TOTAL2|no-outside-price|crypto market capitalisation excluding bitcoin
OTHERS|no-outside-price|crypto market capitalisation excluding the largest
DRV|crypto|DRV token (Derive)
TREAD|crypto|TREAD token (Tread.fi)
PAPER|no-outside-price|Paragon's own index (crypto)
ANSEM|no-outside-price|Paragon's own index (crypto)
HYPE2|no-outside-price|the square of HYPE (an invented index)
# ── crypto on builder boards (the first board is crypto throughout)
BTC|crypto|bitcoin
ETH|crypto|ether
SOL|crypto|SOL
XRP|crypto|XRP
XMR|crypto|monero
ZEC|crypto|zcash
SUI|crypto|SUI
LTC|crypto|litecoin
LINK|crypto|chainlink
DOGE|crypto|dogecoin
BNB|crypto|BNB
BCH|crypto|bitcoin cash
ADA|crypto|cardano
ENA|crypto|ENA
PUMP|crypto|PUMP
HYPE|crypto|HYPE
XPL|crypto|XPL
LIT|crypto|LIT
LIGHTER|crypto|LIT
IP|crypto|IP
FARTCOIN|crypto|FARTCOIN
BASED|crypto|BASED
1000PEPE|crypto|PEPE
USDE|crypto|USDe
"""


def table() -> dict:
    out = {}
    for line in TABLE.strip().splitlines():
        if line.startswith("#") or not line.strip():
            continue
        k, c, name = line.split("|")
        assert k not in out, k
        out[k] = (c, name)
    return out


def classify(market: str, first_board: bool) -> tuple:
    """(class, plain name of the underlying)."""
    if first_board:
        return "crypto", market
    t = table()
    if market in t:
        return t[market]
    return t.get(market.split(":", 1)[1], ("unsure", "not in the builder's table"))
