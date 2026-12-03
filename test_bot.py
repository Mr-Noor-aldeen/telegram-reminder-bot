import os
from bot import Bot
def make():
    sent=[]; return Bot("x", api=lambda m, **p: sent.append(p) or {"result":[]}), sent
def test_remind_list_fire():
    b,s=make(); b.handle(1,"/remind 5 call family",now=1000)
    assert "#1" in s[-1]["text"]
    b.handle(1,"/list",now=1000); assert "call family" in s[-1]["text"]
    b.fire_due(now=1000+301); assert s[-1]["text"]=="Reminder: call family" and not b.reminders
def test_cancel_only_own():
    b,s=make(); b.handle(1,"/remind 5 a",now=0); b.handle(2,"/cancel 1"); assert s[-1]["text"]=="Not found."
    b.handle(1,"/cancel 1"); assert s[-1]["text"]=="Cancelled."
