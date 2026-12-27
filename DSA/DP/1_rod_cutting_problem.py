# Problem statement
# Given a rod of length n inches and an array price[], where price[i] denotes the
# value of a piece of length i (1-based Index). Determine the maximum value
# obtainable by cutting up the rod and selling the pieces.

def brute_force( price ):
   n = len( price )
   def cutrod( n ): # n : length of the rod
      max_money = 0
      if n > 0:
         for i in range( 1, n + 1 ):
            max_money = max( max_money, price[ i - 1 ] + cutrod( n - i ) )
      return max_money
   return cutrod( n )

def memoization_2d( price ):
   length = len( price )
   # I am trying to store max cumulative price.
   # For each length, if make cut of size i, each array inside the memoization stores
   # best values for different size of the rod starting from length to 1.
   memoization = []
   # Instead of returning max( memoization[ length - n ] ),
   # calculate and store max value for each rod length
   # per_size_cache = [] 
   def cutrod( n ): # n : length of the rod
      if n == 0:
         return 0
      if len( memoization ) < length + 1 - n: # Initialize Memoization
         memoization.append( [] )
      if len( memoization[ length - n ] ) != n: # Memoization not populated
         cache_max = 0
         for i in range( 1, n + 1 ):
            total_price = price[ i - 1 ] + cutrod( n - i )
            memoization[ length - n ].append( total_price )
            cache_max = max( cache_max, total_price )
         # per_size_cache.append( cache_max )
      # return per_size_cache[ n - 1 ]
      return max( memoization[ length - n ] )
   return cutrod( length )

def memoization_1d( price ):
   length = len( price )
   # calculate and store max value for each rod length
   # This is same as memoization_2d with only difference being, we calculate the max
   # and store only that instead of storing for all the un-optimized paths as well.
   per_size_cache = [] 
   def cutrod( n ): # n : length of the rod
      if n == 0:
         return 0
      if len( per_size_cache ) < n:
         cache_max = 0
         for i in range( 1, n + 1 ):
            total_price = price[ i - 1 ] + cutrod( n - i )
            cache_max = max( cache_max, total_price )
         per_size_cache.append( cache_max )
      return per_size_cache[ n - 1 ]
   return cutrod( length )

def tabulation( price ):
   n = len( price )
   table = [ -1 for _ in range(n) ]
   for i in range( 1, n+1 ):
      full_rod = price[i-1]
      split_rod = 0
      if i > 1: # If the rod can be divided into more than 1 piece ( i.e length > 1 )
         for j in range( 1, i ): # Try to break the rod into multiple sizes
            # smaller than `i` and check for max price
            # try to divide the rod into different available sizes,
            # and store the max price for each rod of length i
            # Splitting rod of size ( i - 1 ) into ( j - 1 ) and ( i - j - 1 )
            split_rod = max( split_rod, price[ j - 1 ] + table[ i - j - 1 ] )
            # Since we would have already stored max value
            # for rod of length x, fetch it
            # We dont have to do 
            # price[ j - 1 ] + max( price[ i - j - 1 ], table[ i - j - 1 ] )
            # instead we did price[ j - 1 ] + table[ i - j - 1 ] ).
            # every entry in table is already storing max value
            # ( since we are iterating in increasing order )
            # So we dont have to compare for sub-problem again.
      table[ i - 1 ] = max( full_rod, split_rod )
   return table[-1] # We are optimizing in each iteration. So last value is max

def knapsack_style_bruteforce( price ):
   # Instead of breaking the rod, try to make the rod of length n while maintaining
   # max price. Almost reverse of the previous approaches.
   # This is a special case in knapsack. Only difference is the rod size after the
   # construction should be strictly equal to length, but in knapsack proble,
   # the weight in the sack can be less that the max weight supported as long as
   # the value of items is highest.
   length = len( price )
   def makerod( i, n ):
      # Stop when exact target length is reached or no piece sizes remain
      if n == length or i > length:
         return 0
      take, no_take = 0, 0
      if n + i <= length:
         take = price[i - 1] + makerod(i, n + i)
         no_take = makerod(i + 1, n)
      return max(take, no_take)
   return makerod(1, 0)

if __name__ == '__main__':
   testcase = [
      ( [1, 5, 8, 9, 10, 17, 17, 20], 22 ),
      ( [3, 5, 8, 9, 10, 17, 17, 20], 24 ),
      ( [3], 3 ),
      ( [1, 50, 1, 1, 1], 101 )
   ]
   for input,output in testcase:
      assert brute_force( input ) == output
      assert memoization_2d( input ) == output
      assert memoization_1d( input ) == output
      assert tabulation( input ) == output
      assert knapsack_style_bruteforce( input ) == output