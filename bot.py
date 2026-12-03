"""Telegram reminder bot using only the standard library (Bot API long polling).
Commands: /start, /remind <minutes> <text>, /list, /cancel <id>
Run: BOT_TOKEN=123:abc python bot.py
"""
import json, os, re, time, urllib.parse, urllib.request

class Bot:
    def __init__(self, token, api=None):
        self.base=f"https://api.telegram.org/bot{token}/"; self.api=api or self._http
        self.reminders=[]; self.next_id=1; self.offset=0
    def _http(self, method, **params):
        data=urllib.parse.urlencode(params).encode()
        with urllib.request.urlopen(self.base+method, data, timeout=60) as r:
            return json.load(r)
    def send(self, chat, text): self.api("sendMessage", chat_id=chat, text=text)
    def handle(self, chat, text, now=None):
        now=now or time.time(); text=(text or "").strip()
        if text.startswith("/start"):
            return self.send(chat,"Hi. Use /remind <minutes> <text>, /list, /cancel <id>.")
        m=re.match(r"/remind\s+(\d+)\s+(.+)",text,re.S)
        if m:
            rid=self.next_id; self.next_id+=1
            self.reminders.append({"id":rid,"chat":chat,"due":now+int(m[1])*60,"text":m[2]})
            return self.send(chat,f"Reminder #{rid} set for {m[1]} min.")
        if text.startswith("/list"):
            mine=[r for r in self.reminders if r["chat"]==chat]
            return self.send(chat,"\n".join(f"#{r['id']} in {max(0,int((r['due']-now)/60))} min: {r['text']}" for r in mine) or "No reminders.")
        m=re.match(r"/cancel\s+(\d+)",text)
        if m:
            n=len(self.reminders)
            self.reminders=[r for r in self.reminders if not(r["id"]==int(m[1]) and r["chat"]==chat)]
            return self.send(chat,"Cancelled." if len(self.reminders)<n else "Not found.")
        self.send(chat,"Unknown command. Try /start.")
    def fire_due(self, now=None):
        now=now or time.time()
        for r in [r for r in self.reminders if r["due"]<=now]:
            self.send(r["chat"],"Reminder: "+r["text"]); self.reminders.remove(r)
    def poll_once(self):
        res=self.api("getUpdates", offset=self.offset, timeout=20)
        for u in res.get("result",[]):
            self.offset=u["update_id"]+1
            msg=u.get("message") or {}
            if "text" in msg: self.handle(msg["chat"]["id"],msg["text"])
        self.fire_due()

if __name__=="__main__":
    bot=Bot(os.environ["BOT_TOKEN"])
    while True: bot.poll_once()
