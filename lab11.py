# Intermediate programming practice: async and sockets.
#
# For EACH problem, work out your problem-solving OUTLINE first, then implement it (you
# may use an AI assistant to help - see the README). The async parts must actually run
# their work CONCURRENTLY (that's the whole point), not one after another.
#
# Do not rename the functions - the tests use these names.

import asyncio
import socket


async def gather_doubled(numbers):
    async def double(n):
        return n * 2

    return await asyncio.gather(*(double(n) for n in numbers))


async def fastest(jobs):
    async def run(lable, delay):
        await asyncio.sleep(delay)
        return lable

    for i in asyncio.as_completed(run(l, d) for l, d in jobs):
        return await i

def echo_once(host, port, message):
    with socket.socket() as s:
        s.connect((host, port))
        s.sendall(message.encode())
        data = s.recv(1024)

    return data.decode()


def main():
    # Optional scratch space - try the async parts here, e.g.:
    # print(asyncio.run(gather_doubled([1, 2, 3, 4])))   # [2, 4, 6, 8]
    #print(asyncio.run(fastest([("A", 0.06), ("B", 0.02), ("C", 0.04)])))
    #print(echo_once("127.0.0.1", 50011, "hello"))   # returns "hello"   (against an echo server))
    pass


if __name__ == "__main__":
    main()
