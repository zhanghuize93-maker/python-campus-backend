"""本机聊天演示。同步数据库查询交给线程池。"""
import asyncio
import re

import websockets
from websockets.exceptions import ConnectionClosed

import config
import mysql_pooldb as db


async def reply(message):
    match = re.fullmatch(r"(.{1,255})在吗[？?]", message)
    if match:
        row = await asyncio.to_thread(
            db.one, "SELECT stu_name FROM student WHERE stu_name=%s AND is_del=0 LIMIT 1",
            (match.group(1),),
        )
        return row["stu_name"] + "在家，你有什么事吗？" if row else "你所找的人不存在"
    return "您所拨打电话已关机" if re.search("有.*钱|借", message) else "ok"


async def echo(socket):
    try:
        async for message in socket:
            if not isinstance(message, str):
                await socket.close(1003, "text only")
                return
            try:
                await socket.send(await reply(message))
            except db.DB_ERRORS:
                await socket.send("数据库暂不可用")
    except ConnectionClosed:
        return


async def main():
    async with websockets.serve(echo, host="127.0.0.1", port=config.WS_PORT, max_size=4096):
        await asyncio.Future()


if __name__ == "__main__":
    asyncio.run(main())
