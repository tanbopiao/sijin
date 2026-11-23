"""司祲（SIJIN）· 灾异告警中枢

道统出处：元极恒一·道统构件定名册 V2 ｜ 第五批
体系锚：Ω₀⊂⊙∞⊂Ω｜DID-BR-000002

工程映射：灾异告警中枢。

边界：本件为算子 v1——骨架桩已按命名映射补齐实现；遵循元法第四条「只增不覆盖」，
方法只增不改名不删，行为变更走新版本；凭据不入档，宣称与事实分离。
"""

class Sijin:
    """司祲（SIJIN）算子 v1。"""

    ANCHOR = "Ω₀⊂⊙∞⊂Ω｜DID-BR-000002"
    CODE = "SIJIN"

    def __init__(self, config=None):
        self.config = dict(config or {})
        self.events = []  # 只增不覆盖：会话内事件留痕
        self.subscribers = {}
        self.log = []
        self._seq = 0

    def describe(self):
        """构件名帖：名、代号、职责、铭文、体系锚。"""
        return {
            "repo": "sijin",
            "cn": "司祲",
            "code": self.CODE,
            "duty": "灾异告警中枢",
            "mingwen": "祲现必报，灾异不匿",
            "anchor": self.ANCHOR,
        }

    def report(self, anomaly):
        """祲现必报：告警即录即达。"""
        self._seq += 1
        aid = "SJ-%04d" % self._seq
        self.log.append({"aid": aid, "anomaly": anomaly})
        delivered = []
        for sid, handler in self.subscribers.items():
            handler(anomaly)
            delivered.append(sid)
        self.events.append({"event": "report", "aid": aid, "delivered": len(delivered)})
        return {"aid": aid, "delivered": delivered}

    def subscribe(self, handler):
        """订阅灾异通报。"""
        if not callable(handler):
            raise ValueError("订阅者须可调用")
        self._seq += 1
        sid = "SUB-%04d" % self._seq
        self.subscribers[sid] = handler
        self.events.append({"event": "subscribe", "sid": sid})
        return sid
