"""Project model, screen/widget operations, and curated vertical templates."""

from __future__ import annotations

from datetime import datetime, timezone
from typing import Any, Dict, List, Optional


DEVICE_PRESETS: Dict[str, Dict[str, Any]] = {
    "wechat-miniprogram": {"width": 390, "height": 844, "label": "微信小程序 (390×844)", "proto2_device": "@iphone"},
    "iphone-15": {"width": 393, "height": 852, "label": "iPhone 15 (393×852)", "proto2_device": "@iphone"},
    "mobile-375": {"width": 375, "height": 812, "label": "Mobile 375×812", "proto2_device": "@iphone"},
    "web-1440": {"width": 1440, "height": 900, "label": "Desktop Web (1440×900)", "proto2_device": "customize"},
}


def create_empty_project(
    name: str,
    city: str = "贵州省贵阳市",
    device: str = "wechat-miniprogram",
    description: str = "",
) -> Dict[str, Any]:
    if device not in DEVICE_PRESETS:
        raise ValueError(f"Unsupported device '{device}'. Choose from: {', '.join(DEVICE_PRESETS)}")
    preset = DEVICE_PRESETS[device]
    now = datetime.now(timezone.utc).isoformat()
    return {
        "schemaVersion": "1.0.0",
        "name": name,
        "slug": "modao-prototype",
        "city": city,
        "description": description or f"{city}交互式产品原型",
        "device": device,
        "viewport": {"width": preset["width"], "height": preset["height"]},
        "brand": {
            "title": name,
            "subtitle": f"{city}本地数字化服务平台",
            "tagline": "爽爽贵阳 · 同城精准获客",
        },
        "tokens": {
            "primary": "#0F5C4D",
            "primaryDark": "#093E34",
            "primarySoft": "#E7F3F0",
            "accent": "#BD351C",
            "accentSoft": "#FDECE8",
            "gold": "#8C580A",
            "goldSoft": "#FDF5E6",
            "background": "#F5F6F4",
            "surface": "#FFFFFF",
            "ink": "#18201E",
            "inkMuted": "#56635F",
            "border": "#E2E8E5",
        },
        "screens": [],
        "domainData": {},
        "createdAt": now,
        "updatedAt": now,
    }


def add_screen(
    project: Dict[str, Any],
    screen_id: str,
    title: str,
    role: str = "page",
    subtitle: str = "",
    as_overlay: bool = False,
) -> Dict[str, Any]:
    if any(s["id"] == screen_id for s in project["screens"]):
        raise ValueError(f"Screen ID already exists: {screen_id}")
    vp = project["viewport"]
    screen = {
        "id": screen_id,
        "title": title,
        "subtitle": subtitle,
        "role": role,
        "width": vp["width"],
        "height": vp["height"],
        "asOverlay": as_overlay,
        "background": project["tokens"]["background"],
        "widgets": [],
    }
    project["screens"].append(screen)
    return screen


def get_screen(project: Dict[str, Any], screen_id: str) -> Dict[str, Any]:
    for s in project["screens"]:
        if s["id"] == screen_id:
            return s
    raise KeyError(f"Screen not found: {screen_id}")


def remove_screen(project: Dict[str, Any], screen_id: str) -> Dict[str, Any]:
    for i, s in enumerate(project["screens"]):
        if s["id"] == screen_id:
            return project["screens"].pop(i)
    raise KeyError(f"Screen not found: {screen_id}")


def add_widget(
    project: Dict[str, Any],
    screen_id: str,
    widget_id: str,
    widget_type: str,
    label: str,
    x: int,
    y: int,
    w: int,
    h: int,
    style: Optional[Dict[str, Any]] = None,
    link_to: Optional[str] = None,
    props: Optional[Dict[str, Any]] = None,
) -> Dict[str, Any]:
    allowed = {"card", "button", "text", "search", "input", "tabbar", "badge", "banner"}
    if widget_type not in allowed:
        raise ValueError(f"Unsupported widget type '{widget_type}'. Allowed: {sorted(allowed)}")
    screen = get_screen(project, screen_id)
    if any(wd["id"] == widget_id for wd in screen["widgets"]):
        raise ValueError(f"Widget ID '{widget_id}' already exists on screen '{screen_id}'")
    widget = {
        "id": widget_id,
        "type": widget_type,
        "label": label,
        "x": int(x),
        "y": int(y),
        "w": int(w),
        "h": int(h),
        "style": style or {},
        "linkTo": link_to,
        "props": props or {},
    }
    screen["widgets"].append(widget)
    return widget


def remove_widget(project: Dict[str, Any], screen_id: str, widget_id: str) -> Dict[str, Any]:
    screen = get_screen(project, screen_id)
    for i, w in enumerate(screen["widgets"]):
        if w["id"] == widget_id:
            return screen["widgets"].pop(i)
    raise KeyError(f"Widget '{widget_id}' not found on screen '{screen_id}'")


def build_guiyang_lead_template(name: str = "筑城优客 · 贵阳本地获客小程序") -> Dict[str, Any]:
    """Build the curated 5-screen Guiyang local customer acquisition mini-program project."""
    proj = create_empty_project(
        name=name,
        city="贵州省贵阳市",
        device="wechat-miniprogram",
        description="面向贵州省贵阳市六大城区（观山湖/南明/云岩/花溪/白云/乌当）实体商家的本地同城精准获客、领券到店核销、表单留资、企微引流与裂变分销小程序原型 DEMO。",
    )
    proj["slug"] = "guiyang-lead-miniprogram"
    proj["brand"] = {
        "title": "筑城优客",
        "subtitle": "爽爽贵阳 · 本地同城精准获客小程序",
        "tagline": "LBS 商圈引流 · 到店核销 · 企微留资 · 推荐官裂变",
        "city": "贵阳市",
        "province": "贵州省",
    }

    proj["domainData"] = {
        "districts": [
            {"id": "all", "name": "全贵阳", "hotspots": "6大城区 · 386家认证商家", "activeLeads": 1248},
            {"id": "guanshanhu", "name": "观山湖区", "hotspots": "金融城 · 世纪城 · 悦然时光", "activeLeads": 392},
            {"id": "nanming", "name": "南明区", "hotspots": "花果园 · 青云市集 · 甲秀楼", "activeLeads": 348},
            {"id": "yunyan", "name": "云岩区", "hotspots": "喷水池 · 大十字 · 未来方舟", "activeLeads": 276},
            {"id": "huaxi", "name": "花溪区", "hotspots": "溪北溪南 · 大学城 · 青岩古镇", "activeLeads": 142},
            {"id": "baiyun", "name": "白云/乌当", "hotspots": "梵华里 · 保利温泉 · 泉湖公园", "activeLeads": 90},
        ],
        "categories": [
            {"id": "food", "name": "黔味探店", "badge": "酸汤/烙锅", "leads": "今日+184单"},
            {"id": "beauty", "name": "美业康养", "badge": "头疗/美甲", "leads": "高复购"},
            {"id": "home", "name": "家装量房", "badge": "0元报价", "leads": "客单¥3万+"},
            {"id": "travel", "name": "周边民宿", "badge": "青岩/红枫湖", "leads": "周末爆满"},
            {"id": "b2b", "name": "同城企服", "badge": "财税/代运营", "leads": "B端线索"},
            {"id": "edu", "name": "运动私教", "badge": "普拉提/网球", "leads": "体验转卡"},
        ],
        "offers": [
            {
                "id": "offer-suantang",
                "title": "黔山红酸汤鱼 · 双人青云市集探店霸王餐",
                "merchant": "黔山老凯红酸汤（青云市集旗舰店）",
                "district": "nanming",
                "districtLabel": "南明区 · 青云市集",
                "category": "food",
                "distance": "1.2km",
                "price": 68,
                "originalPrice": 198,
                "commission": 12,
                "claimed": 428,
                "quota": 500,
                "conversionTag": "到店核销率 76%",
                "leadType": "领券到店 + 加企微送冰浆",
                "image": "/images/guiyang-food.jpg",
                "phone": "0851-8582-1908",
                "highlights": [
                    "凯里古法野生毛辣果自然发酵红酸汤锅底",
                    "现杀清江鱼 2.2 斤 + 贵州折耳根蘸水 + 手搓玫瑰冰浆 2 碗",
                    "到店扫码核销并添加门店企微，额外赠送丝娃娃拼盘 1 份",
                ],
                "reviews": [
                    {"user": "林女士 · 花果园", "score": "5.0", "text": "周末带外地朋友去青云市集打卡，68元双人餐太划算了，核销秒出券！"},
                    {"user": "周先生 · 喷水池", "score": "4.9", "text": "酸汤很正宗，加了店长企微还领了免费停车券。"},
                ],
            },
            {
                "id": "offer-tea-spa",
                "title": "云端林城 · 90分钟非遗苗药头疗+禅茶体验卡",
                "merchant": "栖林养生美学空间（金融城MAX店）",
                "district": "guanshanhu",
                "districtLabel": "观山湖区 · 金融城",
                "category": "beauty",
                "distance": "0.8km",
                "price": 59,
                "originalPrice": 268,
                "commission": 18,
                "claimed": 264,
                "quota": 300,
                "conversionTag": "企微沉淀率 89%",
                "leadType": "预约锁客 + 专属顾问1v1",
                "image": "/images/guiyang-interior.jpg",
                "phone": "0851-8477-3210",
                "highlights": [
                    "贵州雷山草本苗药熏蒸 + 经络肩颈疏通 60 分钟",
                    "独立落地窗茶室享湄潭翠芽现泡春茶 + 轻食点心",
                    "观山湖白领午休/下班专享，预约不推销、支持随时退",
                ],
                "reviews": [
                    {"user": "陈小姐 · 金融城", "score": "5.0", "text": "就在写字楼对面，环境高级又安静，已经拉了3个同事一起团。"},
                ],
            },
            {
                "id": "offer-home-design",
                "title": "贵阳新房/老房翻新 · 0元上门量房+3套3D报价方案",
                "merchant": "筑居整装设计院（花果园双子塔展厅）",
                "district": "nanming",
                "districtLabel": "南明区 · 花果园",
                "category": "home",
                "distance": "2.4km",
                "price": 0,
                "originalPrice": 1200,
                "commission": 68,
                "claimed": 189,
                "quota": 240,
                "conversionTag": "有效线索率 64%",
                "leadType": "精准留资表单 + 2小时回访",
                "image": "/images/guiyang-hero.jpg",
                "phone": "0851-8591-6688",
                "highlights": [
                    "覆盖花果园/中铁阅山湖/未来方舟/龙湖舜山府等贵阳热门楼盘",
                    "高级设计师免费上门精测户型，48小时出全屋预算清单与动线图",
                    "提交留资即赠《贵阳装修避坑与防潮指南》电子手册 + 到店茶礼",
                ],
                "reviews": [
                    {"user": "王先生 · 观山湖阅山湖", "score": "5.0", "text": "填完户型面积15分钟就有贵阳本地设计师联系约量房，报价非常透明。"},
                ],
            },
            {
                "id": "offer-b2b-douyin",
                "title": "贵阳实体店短视频+团购代运营 · 1元领取同城获客诊断",
                "merchant": "爽城数智增长实验室（喷水池国贸中心）",
                "district": "yunyan",
                "districtLabel": "云岩区 · 喷水池",
                "category": "b2b",
                "distance": "1.9km",
                "price": 1,
                "originalPrice": 899,
                "commission": 35,
                "claimed": 146,
                "quota": 200,
                "conversionTag": "B端签约率 31%",
                "leadType": "商家留资 + 1v1同城投流诊断",
                "image": "/images/guiyang-interior.jpg",
                "phone": "0851-8683-9021",
                "highlights": [
                    "针对贵阳餐饮/美业/教培/汽服门店，定制抖音+小红书+微信同城引流剧本",
                    "赠送 5 位贵阳本地探店达人资源对接名额",
                    "包含门店私域企微活码与小程序裂变活动 SOP 模板",
                ],
                "reviews": [
                    {"user": "李老板 · 未来方舟", "score": "5.0", "text": "做完诊断两周帮我们理顺了团购卡和裂变海报，周末客流涨了四成。"},
                ],
            },
            {
                "id": "offer-huaxi-camp",
                "title": "花溪青岩云涧轻奢民宿 · 周末山野露营+围炉煮茶套票",
                "merchant": "青岩云涧山居（花溪青岩古镇北门）",
                "district": "huaxi",
                "districtLabel": "花溪区 · 青岩古镇",
                "category": "travel",
                "distance": "18.5km",
                "price": 128,
                "originalPrice": 398,
                "commission": 25,
                "claimed": 312,
                "quota": 360,
                "conversionTag": "裂变转发率 42%",
                "leadType": "拼团锁房 + 好友助力减30元",
                "image": "/images/guiyang-hero.jpg",
                "phone": "0851-8320-5518",
                "highlights": [
                    "青岩喀斯特山谷观景露台 + 贵州都匀毛尖围炉煮茶（3-4人份）",
                    "含古镇特色卤猪脚尝鲜券 + 亲子萌宠草坪免费入园",
                    "转发 1 位贵阳好友助力，立享房费直减 ¥80 专属权益",
                ],
                "reviews": [
                    {"user": "张女士 · 世纪城", "score": "4.9", "text": "开车半小时就到，周末遛娃喝茶很舒服，朋友看海报直接下单了。"},
                ],
            },
        ],
        "initialLeads": [
            {"id": "LD-261203-01", "customer": "陈明宇", "phone": "138****6219", "district": "观山湖区·金融城", "offer": "非遗苗药头疗+禅茶体验卡", "source": "首页限时秒杀", "status": "待回访", "time": "3分钟前", "value": "¥59"},
            {"id": "LD-261203-02", "customer": "罗晓静", "phone": "152****8043", "district": "南明区·花果园", "offer": "0元上门量房+3D报价方案", "source": "推荐官海报裂变", "status": "已加企微", "time": "18分钟前", "value": "高意向(118㎡)"},
            {"id": "LD-261203-03", "customer": "杨志强", "phone": "187****3391", "district": "云岩区·喷水池", "offer": "实体店短视频+团购获客诊断", "source": "商圈雷达搜索", "status": "已预约到店", "time": "42分钟前", "value": "B端餐饮(2店)"},
            {"id": "LD-261203-04", "customer": "周婉清", "phone": "139****1157", "district": "南明区·青云市集", "offer": "红酸汤鱼双人探店霸王餐", "source": "好友助力裂变", "status": "已到店核销", "time": "1小时前", "value": "¥68"},
        ],
    }

    # Screen 1: 首页·同城获客精选
    add_screen(proj, "home", "首页·贵阳精选获客", role="home", subtitle="LBS 定位选区 · 爆款引流券 · 商家瀑布流")
    add_widget(proj, "home", "home_topbar", "banner", "贵阳市 · 观山湖区 | 筑城优客", 0, 0, 390, 88, {"bg": "#0F5C4D", "color": "#FFFFFF"})
    add_widget(proj, "home", "home_search", "search", "搜索酸汤鱼 / 青云市集 / 0元量房 / 探店免单", 16, 100, 358, 42, {"bg": "#FFFFFF", "radius": 21})
    add_widget(proj, "home", "home_hero", "banner", "爽爽贵阳 · 同城百店获客补贴季（甲秀楼/观山湖/青云市集）", 16, 154, 358, 152, {"bg": "#093E34", "color": "#FFFFFF", "radius": 16}, link_to="detail")
    add_widget(proj, "home", "home_cats", "card", "行业金刚区：黔味探店 | 美业康养 | 家装量房 | 周边民宿 | 同城企服", 16, 318, 358, 86, {"bg": "#FFFFFF", "radius": 14}, link_to="radar")
    add_widget(proj, "home", "home_flash", "card", "限时抢券：黔山红酸汤鱼双人餐 ¥68（已领428/500）", 16, 416, 358, 126, {"bg": "#FDECE8", "color": "#18201E", "radius": 14}, link_to="detail")
    add_widget(proj, "home", "home_offer_card", "card", "0元量房报价 · 花果园整装设计院 | 一键留资转化", 16, 554, 358, 118, {"bg": "#FFFFFF", "radius": 14}, link_to="detail")
    add_widget(proj, "home", "home_cta", "button", "立即领取贵阳同城专属福利", 16, 686, 358, 48, {"bg": "#D9462B", "color": "#FFFFFF", "radius": 24}, link_to="detail")
    add_widget(proj, "home", "home_tabbar", "tabbar", "首页 | 商圈雷达 | 赚佣裂变 | 商家台", 0, 766, 390, 78, {"bg": "#FFFFFF", "active": "首页"}, link_to="radar")

    # Screen 2: 商圈雷达·贵阳六区线索大厅
    add_screen(proj, "radar", "商圈雷达·六区获客", role="radar", subtitle="花果园 / 金融城 / 喷水池 / 青云市集 / 花溪热力分布")
    add_widget(proj, "radar", "radar_header", "banner", "贵阳同城获客雷达 · 6大核心商圈实时动态", 0, 0, 390, 88, {"bg": "#0F5C4D", "color": "#FFFFFF"})
    add_widget(proj, "radar", "radar_map", "card", "贵阳市商圈热力图：观山湖(392线索) / 南明(348) / 云岩(276) / 花溪(142)", 16, 102, 358, 198, {"bg": "#E7F3F0", "radius": 16})
    add_widget(proj, "radar", "radar_filter", "card", "筛选维度：按距离最近 | 核销率最高 | 佣金最高 | 0元留资", 16, 312, 358, 52, {"bg": "#FFFFFF", "radius": 12})
    add_widget(proj, "radar", "radar_list_1", "card", "栖林养生美学（金融城0.8km）· 苗药头疗体验卡 ¥59 · 企微率89%", 16, 376, 358, 116, {"bg": "#FFFFFF", "radius": 14}, link_to="detail")
    add_widget(proj, "radar", "radar_list_2", "card", "爽城数智实验室（喷水池1.9km）· 门店短视频诊断 ¥1 · B端线索", 16, 504, 358, 116, {"bg": "#FFFFFF", "radius": 14}, link_to="detail")
    add_widget(proj, "radar", "radar_btn", "button", "我要发布贵阳本地门店获客活动", 16, 636, 358, 48, {"bg": "#0F5C4D", "color": "#FFFFFF", "radius": 24}, link_to="merchant")
    add_widget(proj, "radar", "radar_tabbar", "tabbar", "首页 | 商圈雷达 | 赚佣裂变 | 商家台", 0, 766, 390, 78, {"bg": "#FFFFFF", "active": "商圈雷达"}, link_to="home")

    # Screen 3: 福利详情与留资转化页
    add_screen(proj, "detail", "活动详情·留资锁客", role="detail", subtitle="实景展示 · 留资表单 · 核销券码 · 企微/拨号一键转化")
    add_widget(proj, "detail", "detail_cover", "banner", "黔山红酸汤鱼 · 双人青云市集探店霸王餐（¥68 / 原价¥198）", 0, 0, 390, 210, {"bg": "#093E34", "color": "#FFFFFF"})
    add_widget(proj, "detail", "detail_info", "card", "南明区青云市集 · 距您1.2km | 凯里红酸汤锅底+清江鱼+冰浆", 16, 224, 358, 118, {"bg": "#FFFFFF", "radius": 14})
    add_widget(proj, "detail", "detail_form_title", "text", "快速留资预约（自动绑定到店核销券与专属企微顾问）", 16, 356, 358, 28, {"color": "#18201E", "fontSize": 14})
    add_widget(proj, "detail", "detail_input_name", "input", "您的称呼（如：张先生 / 林女士）", 16, 392, 358, 46, {"bg": "#FFFFFF", "radius": 10})
    add_widget(proj, "detail", "detail_input_phone", "input", "手机号（支持微信一键授权填充）", 16, 448, 358, 46, {"bg": "#FFFFFF", "radius": 10})
    add_widget(proj, "detail", "detail_input_district", "input", "所在贵阳城区：观山湖区 / 南明区 / 云岩区 / 花溪区", 16, 504, 358, 46, {"bg": "#FFFFFF", "radius": 10})
    add_widget(proj, "detail", "detail_submit", "button", "立即锁券留资 · 生成核销码并加企微", 16, 570, 358, 52, {"bg": "#D9462B", "color": "#FFFFFF", "radius": 26}, link_to="merchant")
    add_widget(proj, "detail", "detail_share", "button", "分享给贵阳好友赚 ¥12 推荐佣金", 16, 634, 358, 46, {"bg": "#FDF5E6", "color": "#B7791F", "radius": 23}, link_to="fission")
    add_widget(proj, "detail", "detail_back", "button", "返回首页精选", 16, 694, 358, 44, {"bg": "#E7F3F0", "color": "#0F5C4D", "radius": 22}, link_to="home")

    # Screen 4: 推荐官裂变与海报中心
    add_screen(proj, "fission", "筑城推荐官·裂变赚佣", role="fission", subtitle="海报一键生成 · 好友助力减免 · 佣金秒提现")
    add_widget(proj, "fission", "fission_header", "banner", "筑城推荐官 · 累计可提现佣金 ¥486.00（本月邀约34人）", 0, 0, 390, 152, {"bg": "#0F5C4D", "color": "#FFFFFF"})
    add_widget(proj, "fission", "fission_poster", "card", "专属贵阳推广海报预览：扫码领青云市集/观山湖百店补贴券（附小程序码）", 16, 168, 358, 226, {"bg": "#FFFFFF", "radius": 16})
    add_widget(proj, "fission", "fission_tasks", "card", "高佣爆款推单：花果园整装有效留资 ¥68/单 | 金融城头疗 ¥18/单", 16, 408, 358, 140, {"bg": "#FDF5E6", "radius": 14}, link_to="detail")
    add_widget(proj, "fission", "fission_btn_poster", "button", "一键生成贵阳专属推广海报", 16, 564, 358, 50, {"bg": "#D9462B", "color": "#FFFFFF", "radius": 25}, link_to="detail")
    add_widget(proj, "fission", "fission_btn_copy", "button", "复制微信群推广文案与小程序口令", 16, 626, 358, 46, {"bg": "#E7F3F0", "color": "#0F5C4D", "radius": 23})
    add_widget(proj, "fission", "fission_tabbar", "tabbar", "首页 | 商圈雷达 | 赚佣裂变 | 商家台", 0, 766, 390, 78, {"bg": "#FFFFFF", "active": "赚佣裂变"}, link_to="merchant")

    # Screen 5: 商家获客工作台 / 我的CRM
    add_screen(proj, "merchant", "商家获客台·线索CRM", role="merchant", subtitle="今日新线索 · 贵阳各区漏斗 · 一键回访 · 我的核销券")
    add_widget(proj, "merchant", "merchant_header", "banner", "贵阳商家获客驾驶舱 · 今日线索 42 条 | 到店核销 29 单 | ROI 8.4x", 0, 0, 390, 146, {"bg": "#093E34", "color": "#FFFFFF"})
    add_widget(proj, "merchant", "merchant_funnel", "card", "获客转化漏斗：同城曝光 18,420 → 领券留资 428 → 加企微 316 → 成交 192", 16, 160, 358, 128, {"bg": "#FFFFFF", "radius": 14})
    add_widget(proj, "merchant", "merchant_leads", "card", "实时线索池：陈明宇(观山湖·待回访) | 罗晓静(花果园·已加企微) | 杨志强(云岩·B端)", 16, 300, 358, 224, {"bg": "#FFFFFF", "radius": 14})
    add_widget(proj, "merchant", "merchant_publish", "button", "一键发布新的贵阳同城引流活动", 16, 540, 358, 50, {"bg": "#0F5C4D", "color": "#FFFFFF", "radius": 25}, link_to="home")
    add_widget(proj, "merchant", "merchant_export", "button", "导出今日线索至企微 SCRM", 16, 602, 358, 46, {"bg": "#E7F3F0", "color": "#0F5C4D", "radius": 23})
    add_widget(proj, "merchant", "merchant_tabbar", "tabbar", "首页 | 商圈雷达 | 赚佣裂变 | 商家台", 0, 766, 390, 78, {"bg": "#FFFFFF", "active": "商家台"}, link_to="home")

    return proj
