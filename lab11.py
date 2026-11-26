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
    # Outline (write your plan here first):
    # make a coroutine that returns (n * 2)
    # store it in a list but do not run it yet
    # then execute all coroutines
    # then return list
    # TODO (Part 1, async): run one async task per number that returns n * 2, all
    #   CONCURRENTLY with asyncio.gather, and return the results as a list in the same
    #   order as `numbers`.
    async def double(n): #coroutine
        return n * 2

    doubles = []
    for n in numbers: # store coroutines in list 
        doubles.append(double(n))

    results = await asyncio.gather(*doubles)
    return list(results)

    pass


async def fastest(jobs):
    # Outline:
    # need to build coroutine which runs jobs
    # this function also returns the name of the job
    # put all coroutines in list 
    # run entire list and see which completes first
    # 
    #  

    # TODO (Part 2, async): `jobs` is a list of (label, delay) pairs. Start them all
    #   concurrently - each one just does `await asyncio.sleep(delay)` - and return the
    #   label of the FIRST job to finish. (Hint: asyncio.as_completed.)\

    async def run(label, delay): # coroutine def
        await asyncio.sleep(delay)
        return label
    
    coros = [run(label, delay) for label, delay in jobs] # makes list of coroutines

    for finished in asyncio.as_completed(coros): # runs all coroutines at the same time
        return await finished # the first job who completes will trigger this line
    
    pass


def echo_once(host, port, message):
    # Outline:
    # open TCP socket
    # connect it to the host with .connect()
    # use .encode() & send server the msg
    # then receive servers reply
    # 
    # TODO (Part 3, sockets): open a TCP socket and connect to (host, port). Send
    #   `message` (encode it to bytes first), receive the server's reply, and return it
    #   as a string. (Hint: socket.socket, .connect, .sendall, .recv, .decode.)

    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.connect((host, port))
        s.sendall(message.encode())
        data = s.recv(1024)

    return data.decode()

    pass


def main():
    # Optional scratch space - try the async parts here, e.g.:
    # print(asyncio.run(gather_doubled([1, 2, 3, 4])))   # [2, 4, 6, 8]
    pass


if __name__ == "__main__":
    main()
