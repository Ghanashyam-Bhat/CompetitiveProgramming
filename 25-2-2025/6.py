def solution(n, arr, k):
    from statistics import median

    mi = float('inf')
    ma = float('-inf')

    for i in range(0, n, 1):
        end = i + k
        if end <= n:
            sub_seq = arr[i:end]
        else:
            sub_seq = arr[i:] + arr[:(end % n)]
        
        sub_seq.sort()
        m = sub_seq[len(sub_seq) // 2 - 1]  # median for odd-length k; for even, it picks lower mid
        mi = min(mi, m)
        ma = max(ma, m)

    return ma, mi

# def solution( n, arr, k ):
#    subSeqLis = []
#    for i in range( 0, n ):
#       if i+k <= n:
#          subSeq = arr[ i : i+k ]
#       else:
#          subSeq = arr[ i : n ] + arr[ 0: n-k ]
#       subSeq.sort()
#       subSeqLis.append( subSeq )
#    print( subSeqLis)
#    def median( seq ):
#       return seq[ int((k+1)/2)-1 ]

#    mi = max( arr )
#    ma = min( arr )
#    for seq in subSeqLis:
#       print(median( seq ))
#       mi = min( median( seq ), mi )
#       ma = max( median( seq ), ma )
#    return mi, ma

print( solution( 3, [ 1,2,3 ], 2  ) )