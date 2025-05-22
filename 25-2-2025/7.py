def solution( request, health, k ):
   min_req = 0
   servers = list(zip( request, health ))
   servers.sort( key=lambda x:x[0], reverse=True )
   reqs = sum( request )
   for server in servers:
      if server[ 1 ] % k == 0:
         min_req += reqs*( server[ 1 ] // k )
      else:
         min_req += reqs*( server[ 1 ] // k + 1 )
      reqs -= server[0]
   return min_req + 1


def solution(request, health, k):
    from math import ceil

    servers = sorted(zip(request, health), key=lambda x: -x[0])  # reverse sort in one go
    reqs = sum(request)
    min_req = 0

    for req, h in servers:
        rounds = (h + k - 1) // k  # optimized ceil(h / k)
        min_req += reqs * rounds
        reqs -= req

    return min_req + 1


assert solution( [1, 2, 3], [3, 2, 1], 2 ) == 12