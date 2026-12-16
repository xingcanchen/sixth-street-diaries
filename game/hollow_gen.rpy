## 夜晚绳网委托的随机电视墙地图（2026-12-03；D1 机关、D3 多层解谜 2026-12-05）
## 带剧情的固定委托（序章 outer1 / outer2、第四周 deep）仍用 hollow_tv.rpy 里的固定地图。
##
## 生成：节点网格 → 随机生成树（保证连通）→ 再打通一部分墙形成环路（多条路）→
##       终点放在离起点最远的死胡同；门禁卡 / 宝箱 / 共鸣 / 治疗 / 商店放在其它死胡同；
##       四种专属格一半守着死胡同里的奖励（优先道具）、一半做「捷径」（打通一格墙，至少省 4 格路）；
##       找不到值得放的位置就不放——B3：每个专属格都要有价值。
##       D1 机关（都要有用，都不许把人困住）：
##         电梯：某个死胡同里放上楼电梯，楼上是一小片迷宫，放奖励，有时门禁卡也在楼上；
##         单向门：打通一格墙当单向捷径，只能顺着箭头走；
##         限时塌方格：打通一格墙当捷径，进空洞 N 步后塌掉（开局就亮着，格子上写着还剩几步）；
##         开关红蓝墙：红墙守着一个奖励死胡同，开关在另一个死胡同；拨了开关红墙落下，但主路上的蓝墙会升起。
##       D3 多层解谜（第 2、3 档，GEN_TIERS 里写了 floors 的）：
##         第 2 档 2 层、第 3 档 3 层，每层一片迷宫；一楼挑一个离终点远的死胡同放上楼电梯，中间层再挑一个放去下一层的；
##         门禁卡放在最高层最远的死胡同——必须上去再下来。楼上的死胡同也会放奖励和专属格守着的道具。
##         解谜机关按种子轮换（第 2 档每张 1 种、第 3 档 2 种，三种出现得一样多）：
##           拉杆灯门：灯门挡在电梯口，几个拉杆各连几盏灯，踩一下把连着的灯全切换一次；至少要拉两个、单拉一个不够；
##           传送点：一对（优先跨层），走「起点 → 门禁卡 → 终点」至少省 4 格才放；
##           雪花区：楼上一整层看不清（走到旁边也不翻开），楼下死胡同里的信号塔踩一下整片亮。
##         有灯门的图不放开关红蓝墙和塌方格，免得一张图里机关叠太多。
##       最后撒以骸和陷阱（雪花区里至少两个）。
## 每张图都要过这些检查，不过就重新生成（同一个种子结果固定）：
##   1. 只带任何一位代理人（只有她自己的专属格能走）都能到终点；
##   2. 把她的最短路线堵掉以后还能绕到终点 —— 至少两条路，殊途同归；
##   3. 她「扣血最少的路线」的预计扣血占她生命的比例落在这一档的区间里 —— 每张图难度差不多；
##   4. 每个专属格、单向门、塌方格都有价值，每个奖励都拿得到；
##      灯门绕不过去、每个拉杆不经过灯门就够得着、传送点真能省路；
##   5. 不会卡死：不管怎么走（拨开关、过单向门、等塌方），任何时候都还能走到终点。
## 本块不依赖 renpy，tools/gen_check.py 直接读出来批量验证、模拟平衡。
##
## 模型：所有层拼在一张坐标里，楼上的 x 加 off；状态 = (位置, 有门禁卡, 开关状态, 已走步数)，
##       步数只记到最晚的塌方时间为止（再往后都一样）；D3 起再加一项「灯的状态」（位掩码）。规则和 HollowTV.step 一致。

init python:

    import heapq
    from collections import deque

    ## 每档委托的参数。band = 四位代理人「最少扣血路线」平均扣血比例的区间，max = 任何一人的上限
    ## D1：oneway = 单向门个数区间，collapse / sw / up = 出塌方格 / 开关红蓝墙 / 楼上（电梯）的概率
    ## D2：events = 放几个突发事件格（F1 起翻开后显示「！」，第一次踩上去弹事件；12-06 用户要求增多：1/2/2 → 2/3/3）
    ## D3：floors = 每层的节点网格（有这一项就走 _gen_try 里的多层分支，门禁卡在最高层），
    ##     puzzles = 每张图几种解谜机关（GEN_PUZZLES 里挑，不重复），lamps = 灯门可能有几盏灯
    GEN_TIERS = {
        1: dict(nw=6, nh=4, loops=0.30, enemies=(3, 4), traps=(1, 1), emult=1.0, band=(0.10, 0.30), max=0.35,
                gate=0.0, elite=0.5, coins=1, shop=False, oneway=(0, 1), collapse=0.3, sw=0.3, up=0.0, events=2),
        2: dict(floors=[(6, 4), (4, 3)], loops=0.30, enemies=(4, 5), traps=(1, 2), emult=1.1, band=(0.18, 0.40), max=0.48,
                elite=1.0, coins=2, shop=True, oneway=(0, 1), collapse=0.4, sw=0.5, events=3,
                puzzles=1, lamps=(2, 3)),
        3: dict(floors=[(6, 4), (4, 3), (4, 2)], loops=0.28, enemies=(5, 7), traps=(2, 2), emult=1.2, band=(0.25, 0.50), max=0.55,
                elite=1.0, coins=2, shop=True, oneway=(1, 2), collapse=0.5, sw=0.5, events=3,
                puzzles=2, lamps=(3,)),
    }
    GEN_PUZZLES = ("lamp", "tele", "fog")
    GEN_DIRS = ((1, 0), (-1, 0), (0, 1), (0, -1))
    GEN_SKILL_OF = {"ellen": "W", "nicole": "V", "anbi": "Q", "zhuyuan": "J"}
    GEN_ALL_SKILLS = ("W", "V", "Q", "J")

    def gen_enemy_stats(st, emult):
        """以骸的属性按委托档位放大（防御不放大）。HollowTV.simulate 用同一个公式。"""
        return dict(hp=int(st["hp"] * emult), atk=int(st["atk"] * emult), defe=st["defe"])

    def gen_boss_stats(st, emult):
        """先取第4周三级普通精英的整数属性，再叠加芯片/账本；与任务规定的取整顺序一致。"""
        base = gen_enemy_stats(st, FINALE_EMULT)
        return gen_enemy_stats(base, emult / FINALE_EMULT)

    def gen_battle_cost(agent, c, emult, chip_on=False):
        """单人无改装的扣血；打不过返回 None。生成检查默认一周目，分析首领可显式传芯片。"""
        a = AGENTS[agent]
        hp, taken = a["hp"], 0
        for st in ENEMIES[c].get("phases", [ENEMIES[c]]):
            if st.get("chip_only") and not chip_on:
                continue
            s = gen_boss_stats(st, emult) if c == "Z" else gen_enemy_stats(st, emult)
            dmg = max(1, a["atk"] - s["defe"])
            per = max(1, s["atk"] - a["defe"])
            rounds = -(-s["hp"] // dmg)
            taken += (rounds - 1) * per
            if taken >= hp:
                return None
        return taken

    ## ---------- 模型 ----------
    def gen_model(cells, start, goal, off=0, timers=None, lamps=0, levers=None, tele=None):
        """cells：{(x, y): 字符}，第 f 层的格子 x 加 f * off；timers：{塌方格位置: 第几步之后塌}。
        D3：lamps = 灯门有几盏灯，levers = {拉杆位置: 连着哪几盏灯的位掩码}，tele = {传送点: 配对的传送点}（双向都写）。"""
        M = dict(cells=cells, start=start, goal=goal, off=off, timers=dict(timers or {}))
        M["tmax"] = max(M["timers"].values()) if M["timers"] else 0
        gen_set_lamps(M, lamps, levers)
        M["tele"] = dict(tele or {})
        return M

    def gen_set_timer(M, p, t):
        M["timers"][p] = t
        M["tmax"] = max(M["timers"].values())

    def gen_set_lamps(M, lamps, levers):
        M["lamps"], M["full"], M["levers"] = lamps, (1 << lamps) - 1, dict(levers or {})

    def gen_s0(M):
        """状态 = (位置, 有门禁卡, 开关, 已走步数, 灯)。灯 = 灯门上亮着哪几盏（位掩码），开局全灭。"""
        return (M["start"], False, 0, 0, 0)

    def _gen_key(s):
        """去重用的状态（不含步数）：同一个 (位置, 门禁卡, 开关, 灯) 只记最早到的那次。"""
        return (s[0], s[1], s[2], s[4])

    def gen_moves(M, s, skills, blocked=(), use_key=True):
        """从状态 s 走一步能到的 (新状态, 踩上的格子字符, 方向)。规则和 HollowTV.step 一致：
        站在单向门上只能顺着箭头走、也只能顺着箭头走进单向门；塌方格到点就塌（站在上面时可以离开）；
        红墙在开关 0 时关、蓝墙在开关 1 时关；踩上开关就切换；踩上 ^ / _ 换层；
        D3：灯门 D 灯全亮才能走；踩上拉杆 Y 就把它连着的灯全切换一次；踩上传送点 @ 就站到配对的那一格。"""
        p, k, sw, t, lm = s
        cells = M["cells"]
        d0 = ONEWAY_DIR.get(cells.get(p))
        nt = t + 1 if t < M["tmax"] else t
        for d in GEN_DIRS:
            if d0 is not None and d != d0:
                continue
            n = (p[0] + d[0], p[1] + d[1])
            c = cells.get(n)
            if c is None or c == COLLAPSED or n in blocked:
                continue
            if c in SKILL_TILES and c not in skills:
                continue
            if (c == "R" and sw == 0) or (c == "B" and sw == 1):
                continue
            if c == "L" and use_key and not k:
                continue
            if c == "D" and lm != M["full"]:
                continue
            dd = ONEWAY_DIR.get(c)
            if dd is not None and dd != d:
                continue
            if c == COLLAPSE and t >= M["timers"].get(n, 0):
                continue
            q, nlm = n, lm
            if c == "^":
                q = (n[0] + M["off"], n[1])
            elif c == "_":
                q = (n[0] - M["off"], n[1])
            elif c == "@":
                q = M["tele"][n]
            elif c == "Y":
                nlm = lm ^ M["levers"][n]
            if q in blocked:
                continue
            yield (q, k or c == "K", (1 - sw) if c == "S" else sw, nt, nlm), c, d

    def _gen_bfs(M, skills, s0, target, blocked=(), use_key=True):
        """从状态 s0 到位置 target 的最短路线：返回 (位置列表, 到达时的状态)，走不到返回 (None, None)。
        同一个 (位置, 门禁卡, 开关, 灯) 只记最早到的那次：塌方只会让路越来越少，早到能走的路晚到的不一定能走，反过来一定能。"""
        prev = {_gen_key(s0): None}
        q = deque([s0])
        while q:
            s = q.popleft()
            if s[0] == target:
                end, path = s, []
                while s:
                    path.append(s[0])
                    s = prev[_gen_key(s)]
                return path[::-1], end
            if s[0] == M["goal"]:
                continue
            for ns, c, _ in gen_moves(M, s, skills, blocked, use_key):
                if _gen_key(ns) not in prev:
                    prev[_gen_key(ns)] = s
                    q.append(ns)
        return None, None

    def gen_bfs(M, skills, blocked=(), use_key=True):
        """最短路线（位置列表），走不到返回 None。skills = 能走的专属格；use_key=False 时把闸门当普通路。"""
        return _gen_bfs(M, skills, gen_s0(M), M["goal"], blocked, use_key)[0]

    def gen_trip(M, q, skills=(), blocked=()):
        """起点 → 拿 q 格的东西 → 终点，一共几步；走不到返回 None。"""
        p1, s = _gen_bfs(M, skills, gen_s0(M), q, blocked)
        if p1 is None:
            return None
        p2, _ = _gen_bfs(M, skills, s, M["goal"], blocked)
        return None if p2 is None else len(p1) + len(p2) - 2

    def gen_reach(M, skills):
        """能走到的所有位置（不算走到终点以后）。同 _gen_bfs，只记最早到的那次。"""
        s0 = gen_s0(M)
        seen = {_gen_key(s0)}
        q = deque([s0])
        while q:
            s = q.popleft()
            if s[0] == M["goal"]:
                continue
            for ns, c, _ in gen_moves(M, s, skills):
                if _gen_key(ns) not in seen:
                    seen.add(_gen_key(ns))
                    q.append(ns)
        return set(s[0] for s in seen)

    def gen_no_softlock(M, skills):
        """不会卡死：从起点能走到的每一个状态，都还能走到终点。"""
        s0 = gen_s0(M)
        seen = {s0}
        rev = {}
        q = deque([s0])
        goals = []
        while q:
            s = q.popleft()
            if s[0] == M["goal"]:
                goals.append(s)
                continue
            for ns, c, _ in gen_moves(M, s, skills):
                rev.setdefault(ns, []).append(s)
                if ns not in seen:
                    seen.add(ns)
                    q.append(ns)
        ok = set(goals)
        q = deque(goals)
        while q:
            s = q.popleft()
            for ps in rev.get(s, ()):
                if ps not in ok:
                    ok.add(ps)
                    q.append(ps)
        return len(ok) == len(seen)

    def gen_dist(cells, src, skills):
        """从 src 出发到每一格的步数（同一层；闸门、红蓝墙、单向门都当普通路，没有的专属格当墙）。只用来挑捷径位置。"""
        d = {src: 0}
        q = deque([src])
        while q:
            p = q.popleft()
            for dx, dy in GEN_DIRS:
                n = (p[0] + dx, p[1] + dy)
                c = cells.get(n)
                if c is None or n in d or (c in SKILL_TILES and c not in skills):
                    continue
                d[n] = d[p] + 1
                q.append(n)
        return d

    def gen_min_damage(M, agent, emult, skills=None, blocked=()):
        """她走到终点最少要扣多少血（以骸按单人算、陷阱 15）。走不到 / 打不过返回 None。
        skills 默认只有她自己的专属格；blocked 里的格子当墙。"""
        if skills is None:
            skills = (GEN_SKILL_OF[agent],)
        hp = AGENTS[agent]["hp"]
        cost_of = {}
        s0 = gen_s0(M)
        best = {s0: 0}
        h = [(0, 0, s0)]
        tie = 0
        while h:
            d, _, s = heapq.heappop(h)
            if s[0] == M["goal"]:
                return d
            if d > best.get(s, 1e9):
                continue
            for ns, c, _ in gen_moves(M, s, skills, blocked):
                if c not in cost_of:
                    if c in ENEMIES:
                        cost_of[c] = gen_battle_cost(agent, c, emult)
                    elif c == "T":
                        cost_of[c] = 15
                    else:
                        cost_of[c] = 0
                # 守门战单独按人/周校准，不计入原有普通敌人/地形难度带。
                cost = 0 if ns[0] == M.get("gate") else cost_of[c]
                if cost is None:
                    continue
                nd = d + cost + 0.001          # 同样扣血时走近路
                if nd < best.get(ns, 1e9) and nd < hp:
                    best[ns] = nd
                    tie += 1
                    heapq.heappush(h, (nd, tie, ns))
        return None

    def gen_two_routes(M, skills):
        """殊途同归：把第一条路线中间的格子（除了出发的 2 格和终点门口的 3 格）全部堵上，还能走到终点。
        不考虑门禁卡（闸门就在终点门口）。"""
        p1 = gen_bfs(M, skills, use_key=False)
        if p1 is None:
            return False
        return gen_bfs(M, skills, blocked=set(p1[2:-3]), use_key=False) is not None

    ## B3（用户 2026-12-03）：每个专属格都要有价值，不许生成没任何作用的专属格。
    ## 守奖励：它是某个死胡同的唯一入口，里面是宝箱 / 共鸣 / 治疗站 / 商店 / 丁尼；
    ## 捷径：对它的主人来说，走它比绕开它至少少走 GEN_SHORTCUT_STEPS 格（少涨侵蚀），或者少扣血（避开以骸 / 陷阱）。
    GEN_SHORTCUT_STEPS = 4
    GEN_GUARD_LOOT = "CUHM$"
    GEN_LOOT = "CUHM$K"

    def gen_tile_value(M, p, emult):
        """专属格 p 的价值：("guard", 奖励) / ("shortcut", 少走几格, 少扣多少血) / None（没用）。"""
        cells = M["cells"]
        c = cells[p]
        for dx, dy in GEN_DIRS:
            q = (p[0] + dx, p[1] + dy)
            if cells.get(q, "#") in GEN_GUARD_LOOT:
                exits = [1 for ex, ey in GEN_DIRS if (q[0] + ex, q[1] + ey) in cells]
                if len(exits) == 1:
                    return ("guard", cells[q])
        ag = SKILL_OWNER[c]
        sk = (c,)
        a = gen_bfs(M, sk)
        b = gen_bfs(M, sk, blocked={p})
        if a is None:
            return None
        if b is None:
            return ("shortcut", 99, 0)      # 绕不开：唯一的路（正常不会出现，两条路检查会挡掉）
        steps = len(b) - len(a)
        da = gen_min_damage(M, ag, emult)
        db = gen_min_damage(M, ag, emult, blocked={p})
        dmg = int(round((db if db is not None else AGENTS[ag]["hp"]) - (da or 0)))
        if steps >= GEN_SHORTCUT_STEPS or dmg >= 1:
            return ("shortcut", steps, dmg)
        return None

    def gen_tiles_ok(M, emult):
        return all(gen_tile_value(M, p, emult) is not None
                   for p, c in M["cells"].items() if c in SKILL_TILES)

    def gen_mech_value(M, p):
        """单向门 / 塌方格 p 的价值：谁都能走的情况下（不用专属格），走它比绕开它少走几格。
        两种算法取大的：去终点的路；或者它挨着奖励死胡同时，「起点 → 拿奖励 → 终点」这一趟。
        它是唯一的路（会把人困住）返回 None。"""
        a = gen_bfs(M, ())
        b = gen_bfs(M, (), blocked={p})
        if a is None or b is None:
            return None
        best = len(b) - len(a)
        for dx, dy in GEN_DIRS:
            q = (p[0] + dx, p[1] + dy)
            if M["cells"].get(q, "#") in GEN_GUARD_LOOT:
                ta, tb = gen_trip(M, q), gen_trip(M, q, blocked={p})
                if ta is None or tb is None:
                    return None
                best = max(best, tb - ta)
        return best

    def gen_mech_ok(M):
        """D1：单向门、塌方格至少省 GEN_SHORTCUT_STEPS 格；每个奖励、门禁卡都拿得到（专属格全开时）；
        有红墙就得有开关。"""
        cells = M["cells"]
        for p, c in cells.items():
            if c == COLLAPSE or c in ONEWAY_DIR:
                v = gen_mech_value(M, p)
                if v is None or v < GEN_SHORTCUT_STEPS:
                    return False
        chars = set(cells.values())
        if ("R" in chars or "B" in chars) and "S" not in chars:
            return False
        reach = gen_reach(M, GEN_ALL_SKILLS)
        return all(p in reach for p, c in cells.items() if c in GEN_LOOT)

    ## ---------- D3 解谜机关 ----------
    def gen_lamp_pulls(masks, lamps):
        """拉杆掩码 masks、lamps 盏灯：最少拉几个拉杆能全亮（拉两次等于没拉，所以只看拉了哪几个）。全亮不了返回 None。"""
        full = (1 << lamps) - 1
        best = None
        for sub in range(1, 1 << len(masks)):
            x = 0
            for i, m in enumerate(masks):
                if sub >> i & 1:
                    x ^= m
            if x == full:
                c = bin(sub).count("1")
                best = c if best is None else min(best, c)
        return best

    def _gen_masks(R, lamps, k):
        """k 个拉杆的掩码：能全亮；没有「拉一个就全亮」；最少要拉 ≥ 2 个；
        至少一个拉杆不在最省的拉法里（多余，或者拉了帮倒忙）。返回 (掩码列表, 最少拉几个)；做不到返回 None。"""
        full = (1 << lamps) - 1
        for _ in range(100):
            ms = [R.randint(1, full - 1) for _ in range(k)]
            if len(set(ms)) < min(k, full - 1):      # 两盏灯只有两种掩码，三个拉杆必然有一个重复
                continue
            n = gen_lamp_pulls(ms, lamps)
            if n is not None and 2 <= n < k:
                return ms, n
        return None

    def gen_tele_value(M, skills=()):
        """传送点省几格：「起点 → 门禁卡 → 终点」这一趟（没有门禁卡就是起点 → 终点），
        有传送点比把传送点当墙少走几格。走不到返回 None。"""
        K = next((p for p, c in M["cells"].items() if c == "K"), None)
        tp = set(M["tele"])
        if K is None:
            a, b = gen_bfs(M, skills), gen_bfs(M, skills, blocked=tp)
            return None if a is None or b is None else len(b) - len(a)
        a, b = gen_trip(M, K, skills), gen_trip(M, K, skills, blocked=tp)
        return None if a is None or b is None else b - a

    def gen_puzzle_ok(M):
        """D3：灯门拦得住（把它当墙就到不了终点，传送点也绕不过去），每个拉杆不过灯门也走得到；
        传送点至少省 GEN_SHORTCUT_STEPS 格。没有这些机关的图直接通过。"""
        for d in [p for p, c in M["cells"].items() if c == "D"]:
            if gen_bfs(M, GEN_ALL_SKILLS, blocked={d}) is not None:
                return False
            for p in M["levers"]:
                if _gen_bfs(M, GEN_ALL_SKILLS, gen_s0(M), p, blocked={d})[0] is None:
                    return False
        if M["tele"]:
            v = gen_tele_value(M)
            if v is None or v < GEN_SHORTCUT_STEPS:
                return False
        return True

    def gen_check(M, tier):
        """全部检查。通过返回 {代理人: 扣血比例}，否则 None。"""
        if not gen_check_layout(M):
            return None
        return gen_check_balance(M, tier)

    def gen_check_layout(M):
        """和以骸、陷阱无关的检查（以骸、陷阱都能踩过去，不改变路线）：机关价值、每人都能通关、两条路、不会卡死。"""
        if not gen_mech_ok(M) or not gen_puzzle_ok(M):
            return False
        for sk in GEN_ALL_SKILLS:
            if gen_bfs(M, (sk,)) is None or not gen_two_routes(M, (sk,)):
                return False
        # 不会卡死：每位代理人单独、以及好感满了四个专属格都能远程用的时候
        for sk in [(s,) for s in GEN_ALL_SKILLS] + [GEN_ALL_SKILLS]:
            if not gen_no_softlock(M, sk):
                return False
        return True

    def gen_check_balance(M, tier):
        """和以骸、陷阱有关的检查：专属格价值（避开战斗也算）、难度区间。通过返回 {代理人: 扣血比例}。"""
        T = GEN_TIERS[tier]
        if not gen_tiles_ok(M, T["emult"]):
            return None
        fr = {}
        for ag, sk in GEN_SKILL_OF.items():
            d = gen_min_damage(M, ag, T["emult"])
            if d is None:
                return None
            fr[ag] = d / float(AGENTS[ag]["hp"])
            if fr[ag] > T["max"]:
                return None
        avg = sum(fr.values()) / len(fr)
        if not (T["band"][0] <= avg <= T["band"][1]):
            return None
        return fr

    ## ---------- 生成 ----------
    def _gen_maze(R, nodes, loops):
        """随机生成树（Prim）+ 环路。返回 (邻接表, 所有可能的边)。"""
        ns = set(nodes)
        adj = dict((n, set()) for n in nodes)
        allE = set()
        for x, y in nodes:
            if (x + 1, y) in ns:
                allE.add(((x, y), (x + 1, y)))
            if (x, y + 1) in ns:
                allE.add(((x, y), (x, y + 1)))
        allE = sorted(allE)
        seen = {R.choice(nodes)}
        tree = set()
        while len(seen) < len(nodes):
            front = [e for e in allE if (e[0] in seen) != (e[1] in seen)]
            e = R.choice(front)
            tree.add(e)
            seen.add(e[1] if e[0] in seen else e[0])
        for e in allE:
            if e in tree or R.random() < loops:
                adj[e[0]].add(e[1])
                adj[e[1]].add(e[0])
        return adj, allE

    def _gen_upstairs(R, nw, nh, e, off, cells, cell, mid):
        """电梯：节点 e 正上方的一小片迷宫（最多 4×3 个节点）。下楼电梯 _ 在 e 的位置。
        返回楼上的死胡同格子（离电梯从远到近），太少返回 None。"""
        sw_, sh_ = min(4, nw), min(3, nh)
        x0 = R.randint(max(0, e[0] - sw_ + 1), min(e[0], nw - sw_))
        y0 = R.randint(max(0, e[1] - sh_ + 1), min(e[1], nh - sh_))
        nodes = [(x, y) for x in range(x0, x0 + sw_) for y in range(y0, y0 + sh_)]
        adj, allE = _gen_maze(R, nodes, 0.25)
        up = lambda p: (p[0] + off, p[1])
        for n in nodes:
            cells[up(cell(n))] = "."
            for m in adj[n]:
                cells[up(mid(n, m))] = "."
        cells[up(cell(e))] = "_"
        dist = {e: 0}
        q = deque([e])
        while q:
            a = q.popleft()
            for b in adj[a]:
                if b not in dist:
                    dist[b] = dist[a] + 1
                    q.append(b)
        dead = [n for n in nodes if len(adj[n]) == 1 and n != e]
        if len(dead) < 2:
            return None
        dead.sort(key=lambda n: (-dist[n], R.random()))
        return [up(cell(n)) for n in dead]

    def _gen_walls(R, cells, start, goal, walls, skills, cell, mid):
        """能当捷径的墙：打通以后至少省 GEN_SHORTCUT_STEPS 格。
        返回 [(省几格, 随机数, 缺口, (近起点的节点, 另一边的节点), 走到近端要几步)]，省得多的在前。"""
        ds = gen_dist(cells, start, skills)
        dg = gen_dist(cells, goal, skills)
        base = ds.get(goal)
        if base is None:
            return []
        out = []
        for a, b in walls:
            ca, cb, m = cell(a), cell(b), mid(a, b)
            if m in cells:
                continue
            f = ds.get(ca, 999) + 2 + dg.get(cb, 999)
            g = ds.get(cb, 999) + 2 + dg.get(ca, 999)
            if base - min(f, g) >= GEN_SHORTCUT_STEPS:
                ab = (a, b) if f <= g else (b, a)
                out.append((base - min(f, g), R.random(), m, ab, ds[cell(ab[0])]))
        out.sort(reverse=True)
        return out

    def _gen_floors(R, T, nw, nh, OFF, cells, cell, mid, adj, dead, goal_n):
        """D3：楼上各层。1 楼离终点最远的两个死胡同挑一个放上楼电梯；每往上一层，就在这一层离下楼电梯最远的
        两个死胡同里挑一个放再上楼的电梯。每层是一小片迷宫（T["floors"] 的节点网格），要包含下楼电梯的位置。
        返回 (1 楼电梯节点, 各层)；各层 = dict(adj=邻接表, leaves=还空着的死胡同（楼上按离电梯远→近）, down=下楼电梯节点)，
        第 0 层的 leaves 就是 dead 本身。死胡同太少返回 None。"""
        if len(dead) < 4:
            return None
        dg = {goal_n: 0}
        q = deque([goal_n])
        while q:
            a = q.popleft()
            for b in adj[a]:
                if b not in dg:
                    dg[b] = dg[a] + 1
                    q.append(b)
        far = sorted(dead, key=lambda n: (-dg[n], R.random()))
        e = up_node = far[R.randint(0, 1)]
        dead.remove(e)
        cells[cell(e)] = "^"
        lv = [dict(adj=adj, leaves=dead, down=None)]
        nf = len(T["floors"])
        for f in range(1, nf):
            on = lambda p: (p[0] + f * OFF, p[1])
            fw, fh = T["floors"][f]
            # 中间层至少 2 个死胡同（一个放再上楼的电梯），最高层至少 1 个（门禁卡）；不够就只重画这一层（最多 6 次）
            need = 2 if f < nf - 1 else 1
            for _ in range(6):
                x0 = R.randint(max(0, e[0] - fw + 1), min(e[0], nw - fw))
                y0 = R.randint(max(0, e[1] - fh + 1), min(e[1], nh - fh))
                nodes = [(x, y) for x in range(x0, x0 + fw) for y in range(y0, y0 + fh)]
                ad, _ = _gen_maze(R, nodes, 0.25)
                dist = {e: 0}
                q = deque([e])
                while q:
                    a = q.popleft()
                    for b in ad[a]:
                        if b not in dist:
                            dist[b] = dist[a] + 1
                            q.append(b)
                leaves = sorted([n for n in nodes if len(ad[n]) == 1 and n != e], key=lambda n: (-dist[n], R.random()))
                if len(leaves) >= need:
                    break
            else:
                return None
            for n in nodes:
                cells[on(cell(n))] = "."
                for m in ad[n]:
                    cells[on(mid(n, m))] = "."
            cells[on(cell(e))] = "_"
            lv.append(dict(adj=ad, leaves=leaves, down=e))
            if f < nf - 1:
                e = leaves.pop(R.randint(0, 1))
                cells[on(cell(e))] = "^"
        return up_node, lv

    def _gen_try(tier, R, seed=0):
        T = GEN_TIERS[tier]
        multi = "floors" in T                          # D3：第 2、3 档固定多层
        nw, nh = T["floors"][0] if multi else (T["nw"], T["nh"])
        nf = len(T["floors"]) if multi else 1
        W, H = 2 * nw + 1, 2 * nh + 1
        OFF = W + 1
        cell = lambda n: (2 * n[0] + 1, 2 * n[1] + 1)
        mid = lambda a, b: (a[0] + b[0] + 1, a[1] + b[1] + 1)
        at_f = lambda f, p: (p[0] + f * OFF, p[1])    # 第 f 层的格子 → 模型坐标
        # D3 解谜种类按种子轮着来（不用随机：灯门比较难放，随机挑的话重试会让它越来越少）：
        # 一种时 灯门 / 传送点 / 雪花区 轮流；两种时轮流去掉其中一种
        puzzles = ()
        if multi:
            k3 = seed % len(GEN_PUZZLES)
            puzzles = (GEN_PUZZLES[k3],) if T["puzzles"] == 1 else tuple(p for i, p in enumerate(GEN_PUZZLES) if i != k3)

        # 1. 随机生成树 + 环路
        nodes = [(x, y) for x in range(nw) for y in range(nh)]
        adj, allE = _gen_maze(R, nodes, T["loops"])
        def link(a, b):
            adj[a].add(b)
            adj[b].add(a)

        def build():
            cs = {}
            for n in nodes:
                cs[cell(n)] = "."
                for m in adj[n]:
                    cs[mid(n, m)] = "."
            return cs

        # 2. 起点在左边一列，至少两个出口；终点 = 离起点最远的死胡同
        start_n = (0, R.randrange(nh))
        while len(adj[start_n]) < 2:
            link(start_n, R.choice([m for a, m in allE if a == start_n] + [a for a, m in allE if m == start_n]))
        dist = {start_n: 0}
        q = deque([start_n])
        while q:
            a = q.popleft()
            for b in adj[a]:
                if b not in dist:
                    dist[b] = dist[a] + 1
                    q.append(b)
        dead = [n for n in nodes if len(adj[n]) == 1 and n != start_n]
        if len(dead) < (6 if "lamp" in puzzles else 4):     # D3 灯门要多几个死胡同放拉杆（先粗筛，省掉后面的计算）
            return None
        goal_n = max(dead, key=lambda n: (dist[n], R.random()))
        if dist[goal_n] < (nw + nh) // 2 + 1:
            return None
        start, goal = cell(start_n), cell(goal_n)
        # 空图先保证两条路：不够就在第一条路线旁边再打通墙（不碰终点所在的死胡同）
        for _ in range(12):
            cells = build()
            M = gen_model(cells, start, goal, OFF)
            if gen_two_routes(M, ()):
                break
            on = set(gen_bfs(M, ()))
            extra = [e for e in allE if e[1] not in adj[e[0]] and goal_n not in e
                     and (cell(e[0]) in on or cell(e[1]) in on)]
            if not extra:
                return None
            link(*R.choice(extra))
        else:
            return None
        if len(adj[goal_n]) != 1:
            return None
        cells[start], cells[goal] = "P", "G"
        dead = [n for n in nodes if len(adj[n]) == 1 and n not in (start_n, goal_n)]   # 打通墙后重新算
        R.shuffle(dead)
        entry = lambda n: mid(n, next(iter(adj[n])))       # 死胡同唯一的入口格

        up_dead = up_node = None
        door, fog = None, []
        if multi:
            # 3–4（D3）：每层都有，门禁卡在最高层离电梯最远的死胡同，闸门守终点门口——必须上去拿了再下来
            got = _gen_floors(R, T, nw, nh, OFF, cells, cell, mid, adj, dead, goal_n)
            if got is None:
                return None
            up_node, lv = got
            K = at_f(nf - 1, cell(lv[-1]["leaves"].pop(0)))
            cells[K] = "K"
            cells[entry(goal_n)] = "L"
            put_at = lambda f, x, c: cells.__setitem__(at_f(f, cell(x)), c)
            # 拉杆灯门：灯门守电梯口（1 楼的上楼电梯；3 层时也可能是 2 楼去 3 楼的电梯），
            #   拉杆在灯门外面的死胡同末端（进去踩一下再出来）。有灯门的图不放塌方格和开关红蓝墙（状态太多）
            if "lamp" in puzzles:
                n = R.choice(T["lamps"])
                k = n + 1 if n == 2 else n + R.randint(0, 1)
                got = _gen_masks(R, n, k)
                if got is None:
                    return None
                spots = [(0, x) for x in dead]
                if nf >= 3 and R.random() < 0.5:
                    B = lv[2]["down"]
                    door = at_f(1, mid(B, next(iter(lv[1]["adj"][B]))))
                    spots += [(1, x) for x in lv[1]["leaves"]]
                else:
                    door = entry(up_node)
                if len(spots) < k + 1:
                    return None
                cells[door] = "D"
                R.shuffle(spots)
                levers = {}
                for (f, x), m in zip(spots, got[0]):
                    lv[f]["leaves"].remove(x)
                    put_at(f, x, "Y")
                    levers[at_f(f, cell(x))] = m
                gen_set_lamps(M, n, levers)
            # 传送点：一对，两头都在还空着的死胡同（放在路上会被路过的人误踩）；先试跨层的。
            #   「起点 → 门禁卡 → 终点」这一趟至少省 GEN_SHORTCUT_STEPS 格，省得最多的那对；也不许绕过灯门
            if "tele" in puzzles:
                ends = [(f, x) for f in range(nf) for x in lv[f]["leaves"]]
                pairs = [(a, b) for i, a in enumerate(ends) for b in ends[i + 1:]]
                R.shuffle(pairs)
                pairs.sort(key=lambda ab: ab[0][0] == ab[1][0])
                base = gen_trip(M, K)
                if base is None:
                    return None
                best = None
                for a, b in pairs[:12]:
                    pa, pb = at_f(a[0], cell(a[1])), at_f(b[0], cell(b[1]))
                    cells[pa] = cells[pb] = "@"
                    M["tele"] = {pa: pb, pb: pa}
                    t = gen_trip(M, K)
                    if t is not None and base - t >= GEN_SHORTCUT_STEPS and (best is None or base - t > best[0]) \
                            and (door is None or gen_bfs(M, GEN_ALL_SKILLS, blocked={door}) is None):
                        best = (base - t, a, b)
                    cells[pa] = cells[pb] = "."
                    M["tele"] = {}
                if best is None:
                    return None
                for f, x in best[1:]:
                    lv[f]["leaves"].remove(x)
                    put_at(f, x, "@")
                pa, pb = at_f(best[1][0], cell(best[1][1])), at_f(best[2][0], cell(best[2][1]))
                M["tele"] = {pa: pb, pb: pa}
            # 雪花区：楼上一整层（不和灯门同层），没点亮时格子里是什么都看不见；
            #   信号塔在下面一层还空着的死胡同（上楼之前顺路能去），没有就放 1 楼
            if "fog" in puzzles:
                ff = R.choice([f for f in range(1, nf) if door is None or f != door[0] // OFF])
                fog = sorted(p for p in cells if p[0] // OFF == ff and p not in M["tele"])
                tf = ff - 1 if lv[ff - 1]["leaves"] else 0
                if len(fog) < 12 or not lv[tf]["leaves"]:
                    return None
                x = R.choice(lv[tf]["leaves"])
                lv[tf]["leaves"].remove(x)
                put_at(tf, x, "I")
        else:
            # 3. 电梯（D1）：某个死胡同放上楼电梯，楼上一小片迷宫
            if R.random() < T["up"] and len(dead) >= 4:
                e = up_node = dead.pop()
                up_dead = _gen_upstairs(R, nw, nh, e, OFF, cells, cell, mid)
                if up_dead is None:
                    return None
                cells[cell(e)] = "^"

            # 4. 闸门（终点门口）+ 门禁卡（某个死胡同，谁都拿得到；有楼上时多半放楼上）
            if len(dead) < 3:
                return None
            if R.random() < T["gate"]:
                cells[entry(goal_n)] = "L"
                if up_dead and R.random() < 0.6:
                    cells[up_dead.pop(0)] = "K"
                else:
                    cells[cell(dead.pop())] = "K"
        # 开关红蓝墙（D1）先占两个死胡同：一个放开关，一个放红墙守的奖励
        sw_node = r_node = None
        if door is None and R.random() < T["sw"] and len(dead) >= 4:
            sw_node, r_node = dead.pop(), dead.pop()

        # 5. 精英守宝箱；其余死胡同：专属格守奖励 / 共鸣 / 治疗 / 商店 / 丁尼
        if dead and R.random() < T["elite"]:
            n = dead.pop()
            cells[cell(n)], cells[entry(n)] = "C", "X"
        skills = list(SKILL_TILES)
        R.shuffle(skills)
        guard = skills[:2]                                 # 两个专属格守死胡同，另两个做捷径
        shortcut = skills[2:]
        loot = ["C", "U", "H"] + (["M"] if T["shop"] else []) + ["$"] * T["coins"]
        R.shuffle(loot)
        if r_node is not None:
            good = [i for i, x in enumerate(loot) if x != "$"]
            cells[cell(r_node)] = loot.pop(good[-1]) if good else "$"
        # D3 多层时 1 楼的死胡同常被拉杆 / 传送点 / 信号塔占满，专属格改守楼上空着的死胡同（里面同样放道具，
        #    楼上原本的共鸣 / 丁尼 / 宝箱就放剩下的死胡同）
        up_guard = [f for f in range(1, nf) for _ in lv[f]["leaves"]] if multi else []
        for sk in guard:
            if dead or up_guard:
                # 专属格守的优先是道具（宝箱 / 共鸣 / 治疗 / 商店），丁尼排最后
                good = [i for i, x in enumerate(loot) if x != "$"]
                item = loot.pop(good[-1]) if good else (loot.pop() if loot else "$")
                if dead:
                    n = dead.pop()
                    cells[cell(n)] = item
                    cells[entry(n)] = sk
                else:
                    f = up_guard.pop(0)
                    n = lv[f]["leaves"].pop()                  # 楼上离电梯最近的死胡同
                    cells[at_f(f, cell(n))] = item
                    cells[at_f(f, mid(n, next(iter(lv[f]["adj"][n]))))] = sk
            else:
                shortcut.append(sk)
        loot_nodes = []
        while dead and loot:
            n = dead.pop()
            cells[cell(n)] = loot.pop()
            loot_nodes.append(n)
        # 楼上的奖励：共鸣 + 丁尼（第 3 档再加宝箱）；D3 多层时 2 楼共鸣 + 丁尼、3 楼宝箱
        if multi:
            for f in range(1, nf):
                items = ["U", "$"] if f == 1 else ["C"]
                R.shuffle(items)
                for x in lv[f]["leaves"][:len(items)]:
                    put_at(f, x, items.pop())
        if up_dead is not None:
            up_loot = ["U", "$"] + (["C"] if tier >= 3 else [])
            R.shuffle(up_loot)
            if not up_dead:
                return None
            for p in up_dead:
                if up_loot:
                    cells[p] = up_loot.pop()

        # 6. 捷径专属格（B3：必须真能省路）：在两段「隔墙相邻、但绕过去很远」的通道之间打通一格墙，
        #    专属格就放在这个新缺口上。没有她：地图和原来一样；有她：至少少走 GEN_SHORTCUT_STEPS 格。
        #    找不到这样的墙就不放这个专属格——宁可少一个，也不出没用的。
        #    （旧做法是放在环路上，但网格图里几乎总有一条一样长的平行路，放了等于没放。）
        busy = set(n for n in nodes if len(adj[n]) == 1) | {goal_n}
        walls = [e for e in allE if e[1] not in adj[e[0]] and not (set(e) & busy)]
        def all_ok():
            return all(gen_bfs(M, (s,)) and gen_two_routes(M, (s,)) for s in SKILL_TILES)
        for sk in shortcut:
            for _, _, m, _, _ in _gen_walls(R, cells, start, goal, walls, (sk,), cell, mid)[:6]:
                cells[m] = sk
                if all_ok():
                    break
                del cells[m]

        # 7–8 的候选位置（D1），都要省 ≥ GEN_SHORTCUT_STEPS 格才放（gen_mech_value）：
        #   主路上的一格通道（堵上它去终点要多绕）；能当捷径的墙；
        #   奖励死胡同的「后门」：死胡同和隔壁通道之间打通一格墙（拿完奖励不用走回头路 / 抄近道去拿）。
        def mech_spots():
            out = []
            base = gen_bfs(M, ())
            for k in range(2, len(base) - 3):
                p = base[k]
                if cells.get(p) == "." and p[0] < OFF and not (p[0] % 2 and p[1] % 2):
                    out.append((p, (p[0] - base[k - 1][0], p[1] - base[k - 1][1]), k))
            for _, _, m, (a, b), near in _gen_walls(R, cells, start, goal, walls, (), cell, mid)[:3]:
                out.append((m, (b[0] - a[0], b[1] - a[1]), near + 1))
            ds = gen_dist(cells, start, ())
            for n in loot_nodes:
                ln = cell(n)
                if cells[ln] not in GEN_GUARD_LOOT or cells.get(entry(n)) != "." \
                        or sum((ln[0] + dx, ln[1] + dy) in cells for dx, dy in GEN_DIRS) != 1:
                    continue
                for dx, dy in GEN_DIRS:
                    m = (n[0] + dx, n[1] + dy)
                    if m in adj and m not in adj[n] and len(adj[m]) > 1 and cells.get(cell(m)) == "." \
                            and mid(n, m) not in cells and cell(m) in ds:
                        out.append((mid(n, m), (dx, dy), ds[cell(m)] + 1))
            R.shuffle(out)
            return out

        def place_mech(char_of, timed):
            for p, d, arrive in mech_spots()[:8]:
                old = cells.get(p)
                cells[p] = char_of(d)
                if timed:
                    gen_set_timer(M, p, arrive + R.randint(2, 4))
                v = gen_mech_value(M, p)
                if v is not None and v >= GEN_SHORTCUT_STEPS and gen_two_routes(M, ()):
                    return True
                if old is None:
                    del cells[p]
                else:
                    cells[p] = old
                if timed:
                    del M["timers"][p]
                    M["tmax"] = max(M["timers"].values()) if M["timers"] else 0
            return False

        # 7. 单向门（D1）：只能顺着前进方向 / 从奖励死胡同往外走
        for _ in range(R.randint(*T["oneway"])):
            place_mech(lambda d: ONEWAY_OF[d], False)

        # 8. 限时塌方格（D1）：进空洞后第 N 步塌掉。N = 直奔过去的步数 + 2～4 步余量
        if door is None and R.random() < T["collapse"]:
            place_mech(lambda d: COLLAPSE, True)

        # 9. 开关红蓝墙（D1）：红墙守一个奖励死胡同（开局关着），开关在另一个死胡同；
        #    拨了开关红墙落下，但主路上的一格蓝墙会升起——拿完奖励要么回去再拨一次，要么绕路。
        if sw_node is not None:
            # 红墙守预留的奖励死胡同；有楼上时一半的机会改拦电梯口（楼上有奖励），预留的那个就只是普通奖励
            n = r_node
            if up_node is not None and cells[entry(up_node)] == "." and R.random() < 0.5:
                n = up_node
            cells[entry(n)] = "R"
            cells[cell(sw_node)] = "S"
            base = gen_bfs(M, ())
            cand = [p for p in base[3:-3] if cells.get(p) == "." and p[0] < OFF]
            R.shuffle(cand)
            for p in cand:
                cells[p] = "B"
                alt = gen_bfs(M, (), blocked={p})
                if alt is not None and 2 <= len(alt) - len(base) <= 12 and gen_two_routes(M, ()):
                    break
                cells[p] = "."

        # 布局检查（和以骸、陷阱无关），过了再撒以骸
        if not gen_check_layout(M):
            return None

        # 10. 以骸和陷阱（不贴着起点；楼上也会有）。难度不在区间就换一种撒法，同一个布局最多试 8 次
        #     D3：雪花区里至少要有 2 个（先撒的两个放进雪花区）
        near_start = lambda p: abs(p[0] - start[0]) + abs(p[1] - start[1]) <= 1
        fogset = set(fog)
        for _ in range(8):
            free = [p for p, c in cells.items() if c == "." and not near_start(p)]
            R.shuffle(free)
            if fogset:
                two = [p for p in free if p in fogset][:2]
                if len(two) < 2:
                    return None
                free = [p for p in free if p not in two] + two[::-1]     # 从末尾取：先取到这两个
            put = []
            for _ in range(R.randint(*T["enemies"])):
                if free:
                    put.append((free.pop(), "E"))
            for _ in range(R.randint(*T["traps"])):
                if free:
                    put.append((free.pop(), "T"))
            for p, c in put:
                cells[p] = c
            fr = gen_check_balance(M, tier)
            if fr is not None:
                break
            for p, c in put:
                cells[p] = "."
        else:
            return None
        floors = [["".join(cells.get((x, y), "#") for x in range(W)) for y in range(H)]]
        for f in range(1, nf if multi else (2 if up_dead is not None else 1)):
            floors.append(["".join(cells.get((x + f * OFF, y), "#") for x in range(W)).replace("_", ELEV_DOWN_CHAR)
                           for y in range(H)])
        timers = dict(((0, p[0], p[1]), t) for p, t in M["timers"].items())
        # D2：突发事件格。第一个放在主路上（谁都会路过），其余随便放在普通路上；种类不重复。
        #     每个事件都有不花代价的选项，所以不影响上面的难度检查。
        route = [p for p in gen_bfs(M, ())[2:-2] if cells.get(p) == "."]
        spots = [p for p, c in cells.items() if c == "." and abs(p[0] - start[0]) + abs(p[1] - start[1]) > 2]
        R.shuffle(route)
        R.shuffle(spots)
        kinds = list(EVENT_KINDS)
        R.shuffle(kinds)
        events = {}
        for p in route[:1] + spots:
            if len(events) >= T["events"]:
                break
            if p not in events and all(abs(p[0] - q[0]) + abs(p[1] - q[1]) > 3 for q in events):
                events[p] = kinds.pop()
        loc = lambda p: (p[0] // OFF, p[0] % OFF, p[1])
        events = dict((loc(p), k) for p, k in events.items())
        spec = dict(floors=floors, timers=timers, events=events)
        if door is not None:
            spec["lamps"] = M["lamps"]
            spec["levers"] = dict((loc(p), m) for p, m in M["levers"].items())
        if M["tele"]:
            spec["tele"] = dict((loc(a), loc(b)) for a, b in M["tele"].items())
        if fog:
            spec["fog"] = sorted(loc(p) for p in fog)
        return spec, fr

    def gen_add_gate(spec):
        """只把最高层的一格普通路改成X。钥匙前的割点可保证必须经过，不移动终点/挖路。"""
        floors = parse_floors(spec)
        off = max(len(r) for f in floors for r in f) + 1
        cells = {(x + f * off, y): c for f, rows in enumerate(floors)
                 for y, row in enumerate(rows) for x, c in enumerate(row) if c != "#"}
        loc = lambda p: (p[0] // off, p[0] % off, p[1])
        start = next(p for p, c in cells.items() if c == "P")
        goal = next(p for p, c in cells.items() if c == "G")
        pack = lambda t: (t[1] + t[0] * off, t[2])
        M = gen_model(cells, start, goal, off, {pack(k): v for k, v in spec["timers"].items()},
                      spec.get("lamps", 0), {pack(k): v for k, v in spec.get("levers", {}).items()},
                      {pack(k): pack(v) for k, v in spec.get("tele", {}).items()})
        path = gen_bfs(M, GEN_ALL_SKILLS)
        order = {}
        for i, p in enumerate(path):
            order.setdefault(p, i)
        candidates = [p for p, c in cells.items() if c == "." and p[0] // off == len(floors) - 1
                      and loc(p) not in spec["events"]]
        # 尽量在刚到最高层时打守门战，减少取钥匙绕路产生的侵蚀/损耗。
        candidates.sort(key=lambda p: (order.get(p, 10 ** 9), p))
        for p in candidates:
            if gen_bfs(M, GEN_ALL_SKILLS, blocked={p}) is None:
                f, x, y = loc(p)
                row = spec["floors"][f][y]
                spec["floors"][f][y] = row[:x] + "X" + row[x + 1:]
                spec["gate"] = (f, x, y)
                return True
        return False

    def gen_map(tier, seed):
        """返回 (地图, {代理人: 预计最少扣血比例})。地图 = {"floors": [每层的行列表], "timers": {(层, x, y): 塌方步数},
        "events": {(层, x, y): 突发事件}}，D3 还可能有 "lamps" / "levers" / "tele" / "fog"（见 HollowTV），
        第3档还包含gate=(层,x,y)、gate_layout_changed（因守门位不可用而重选过布局）。
        直接交给 HollowTV。同一个 (tier, seed) 总是同一张图。"""
        R = random.Random("%d-%d" % (tier, seed))
        changed = False
        for _ in range(3000):
            out = _gen_try(tier, R, seed)
            if out:
                if tier == 3:
                    if not gen_add_gate(out[0]):
                        changed = True
                        continue
                    out[0]["gate_layout_changed"] = changed
                return out
        raise Exception("随机地图生成失败：tier %d seed %d" % (tier, seed))

    def gen_model_of(hx):
        """把一局进行中的 HollowTV 换成生成器的模型（楼上的 x 加 off）。返回 (模型, 当前状态)。
        tools/gen_check.py 的机器人用它找路。"""
        W = max(len(r) for f in hx.floor_rows for r in f)
        off = W + 1
        cells = {}
        for f, cs in enumerate(hx.floors):
            for (x, y), c in cs.items():
                cells[(x + f * off, y)] = c
        g = lambda t: (t[1] + t[0] * off, t[2])
        tm = getattr(hx, "timers", {})
        timers = dict((g(k), t) for k, t in tm.items() if cells.get(g(k)) == COLLAPSE)
        goal = next(p for p, c in cells.items() if c == "G")
        M = gen_model(cells, None, goal, off, timers, getattr(hx, "lamps", 0),
                      dict((g(k), m) for k, m in getattr(hx, "levers", {}).items()),
                      dict((g(a), g(b)) for a, b in getattr(hx, "tele", {}).items()))
        s = ((hx.pos[0] + hx.floor * off, hx.pos[1]), hx.has_key, hx.sw, min(getattr(hx, "steps", 0), M["tmax"]),
             getattr(hx, "lm", 0))
        return M, s
