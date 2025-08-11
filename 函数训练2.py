import requests
def get_city_ip(amap_key):
    url="https://restapi.amap.com/v3/ip"
    params ={
        "key": amap_key,
        "output": "json"
    }
    try:
        response = requests.get(url, params=params, timeout=7)
        response.raise_for_status()
        return response.json()
    except:
        print("失败")
        return None
def parse_location(data):
    if not data or data.get("status") != "1":
        return f"定位失败：{data.get('info', '未知错误')}"

    return (
        f"🌐IP地址：{data.get('ip', '未知')}\n"
        f"📍您的位置是：{data.get('province', '未知')}"f"城市：{data.get('city', '未知')}"
    )
if __name__ == "__main__":
    amap_key="3b2dba00c403feb3a877e231276327d4"
    print("="*50)
    print("会津大学定位系统")
    print("=" * 50)
    location_data = get_city_ip(amap_key)
    if location_data:
        print(parse_location(location_data))