"""مولّد تلقائياً — مكتبة pymysqllock لـ APL.

مكتبة PyMySQLLock للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية PyMySQLLock، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYMYSQLLOCK_FUNCS = {
    "بي_مي_SQL_قفل_قفل_قفل": "PyMySQLLock.lock.Lock",
    "بي_مي_SQL_قفل_قفل_قفل_اكوير": "PyMySQLLock.lock.Lock.acquire",
    "بي_مي_SQL_قفل_قفل_قفل_ريفريش": "PyMySQLLock.lock.Lock.refresh",
    "بي_مي_SQL_قفل_قفل_قفل_ريليس": "PyMySQLLock.lock.Lock.release",
    "بي_مي_SQL_قفل_قفل_قفل_لوكيد": "PyMySQLLock.lock.Lock.locked",
    "بي_مي_SQL_قفل_كونيكتيون_فاكتوري_كونيكتيون_فاكتوري": "PyMySQLLock.connection_factory.ConnectionFactory",
    "بي_مي_SQL_قفل_كونيكتيون_فاكتوري_كونيكتيون_فاكتوري_جديد": "PyMySQLLock.connection_factory.ConnectionFactory.new",
    "بي_مي_SQL_قفل_لوكير_لوكير": "PyMySQLLock.locker.Locker",
    "بي_مي_SQL_قفل_لوكير_لوكير_جلب_كل_لوكس": "PyMySQLLock.locker.Locker.get_all_locks",
    "بي_مي_SQL_قفل_لوكير_لوكير_قفل": "PyMySQLLock.locker.Locker.lock",
}

PYMYSQLLOCK_CONSTS = {
}

IMPORT_MODULES = ['PyMySQLLock', 'PyMySQLLock.connection_factory', 'PyMySQLLock.lock', 'PyMySQLLock.locker']
IMPORT_CHECK = r"(?<![\w.])(?:PyMySQLLock)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYMYSQLLOCK_HELP = [
    "# pymysqllock - مكتبة PyMySQLLock للغة APL",
]

_PYMYSQLLOCK_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pymysqllock_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYMYSQLLOCK_CONSTS:
        return PYMYSQLLOCK_CONSTS[word]
    if word in PYMYSQLLOCK_FUNCS:
        return PYMYSQLLOCK_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYMYSQLLOCK_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYMYSQLLOCK_TOKEN.sub(_pymysqllock_replace, text)
