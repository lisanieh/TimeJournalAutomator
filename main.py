import json
import os.path
from datetime import datetime, timezone, timedelta
from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build

# 這裡要放你剛才勾選的 Scopes
SCOPES = ['https://www.googleapis.com/auth/calendar.readonly']

def main():
    ##google日曆登錄
    creds = None
    # token.json 儲存使用者的存取令牌，第一次跑完會自動產生
    if os.path.exists('token.json'):
        try:
            creds = Credentials.from_authorized_user_file('token.json', SCOPES)
        except Exception as e:
            print(f"Token 已失效，正在自動刪除並重新授權... 錯誤原因: {e}")
            os.remove('token.json')
            creds = None

    # 如果沒有憑證或憑證失效，就要求使用者登入
    if not creds or not creds.valid:
        if creds and creds.expired and creds.refresh_token:
            try:
                creds.refresh(Request())
            except Exception:
                # 如果連 refresh 都失敗（如圖片中的 invalid_grant）
                os.remove('token.json')
                # 重新跑授權流程
                flow = InstalledAppFlow.from_client_secrets_file('credentials.json', SCOPES)
                creds = flow.run_local_server(port=0)
            
        # 儲存憑證，下次不用再登入
        with open('token.json', 'w') as token:
            token.write(creds.to_json())

    service = build('calendar', 'v3', credentials=creds)

    ## 呼叫 API 抓取活動
    # 1. 取得「今天」的日期
    today = datetime.now(timezone.utc).replace(hour=0, minute=0, second=0, microsecond=0)

    # 2. 找到本週一 (weekday() 在 Python 中 週一=0, 週日=6)
    # days_since_monday 會告訴我們今天距離這週一過了幾天
    days_since_monday = today.weekday()

    # 3. 計算「上週一」與「上週日」
    last_monday = today - timedelta(days=days_since_monday + 7)
    last_sunday_end = today - timedelta(days=days_since_monday)

    # 轉換成 Google API 需要的 ISO 格式
    time_min = last_monday.isoformat().replace('+00:00', 'Z')
    time_max = last_sunday_end.isoformat().replace('+00:00', 'Z')

    print(f"查詢區間：{last_monday.date()} 00:00 至 {last_sunday_end.date()} 00:00")
    
    # 呼叫 API 時，同時設定 timeMin 與 timeMax
    events_result = service.events().list(
        calendarId='primary', 
        timeMin=time_min,
        timeMax=time_max,      # 增加這行，確保只抓到現在為止
        singleEvents=True,
        orderBy='startTime'
    ).execute()
    events = events_result.get('items', [])

    if not events:
        print('找不到活動。')
    
    # print(json.dumps(events[0], separators=(',\n', ':')))
    color_states = {}
    print(f"{'活動名稱':<15} | {'顏色ID':<6} | {'持續分鐘'}")
    print("-" * 40)
    
    for event in events:
        summary = event.get('summary', '無標題')
        color_id = event.get('colorId', 'default')
        start_str = event['start'].get('dateTime', event['start'].get('date'))
        end_str = event['end'].get('dateTime', event['start'].get('date'))
        
        if start_str and end_str:
            try:
                start_time = datetime.fromisoformat(start_str.replace('Z', '+00:00'))
                end_time = datetime.fromisoformat(end_str.replace('Z', '+00:00'))
                duration = end_time - start_time
                hours = duration.total_seconds() / 3600
                
                if color_id in color_states:
                    color_states[color_id] += hours
                else:
                    color_states[color_id] = hours
                print(f"{summary:<15} | {color_id:<8} | {hours} 小時")   
            except Exception as e:
                print(f"無法解析時間:{summary}, {e}")
                hours = 'N/A'
    print("-" * 40)
    print("統計結果 (顏色 ID : 總小時數):")
    print(color_states)
    
    with open('data.json', 'w', encoding='utf-8') as f:
        json.dump(color_states, f, indent=4)
    print("已更新 data.json 檔案。")
    
if __name__ == '__main__':
    main()