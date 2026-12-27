# https://www.geeksforgeeks.org/problems/0-1-knapsack-problem0945/1
# Given two arrays, val[] and wt[], where each element represents the value and 
# weight of an item respectively, and an integer W representing the maximum capacity
# of the knapsack (the total weight it can hold).

# - Put the items into the knapsack such that the total value obtained is maximum 
#   without exceeding the capacity W.
# - You can either include an item completely or exclude it entirely, fractional
#   selection of items is not allowed.
# - Each item is available only once.

def knapsack_bruteforce( w, val, wt ):
   total_items = len( val )
   def fill_bag( item_ptr, total_weight ):
      # Note: We dont want to return early for wt[ item_ptr ] > w, because
      # wt[] can be in any order—a heavy item can be followed by a light item.
      # Hence we should proceed with exclude case for this.
      # If it was sorted list, then we could have returned early, because we would
      # have been sure that no next item would fit.
      if item_ptr >= total_items or total_weight >= w:
         return 0
      include, exclude = 0,0
      if wt[item_ptr] + total_weight <= w:
         # For include case, we have to select next item
         # because 1 item can be selected only once
         include = val[item_ptr] + fill_bag(item_ptr+1, total_weight+wt[item_ptr])
      exclude = fill_bag(item_ptr+1, total_weight)
      return max(include, exclude)
   return fill_bag( 0, 0 )

def knapsack_memoize( w, val, wt ):
   total_items = len( val )
   memoize_cache = [ -1 for _ in range(total_items) ]
   # Store what is the max value corresponding to each item ptr
   # in the order same as that of wt and val

   def fill_bag( item_ptr, total_weight ):
      if item_ptr >= total_items or total_weight >= w:
         return 0
      elif memoize_cache[ item_ptr ] != -1:
         return memoize_cache[ item_ptr ]
      include, exclude = 0,0
      if wt[item_ptr] + total_weight <= w:
         next_fillbag = fill_bag(item_ptr+1, total_weight+wt[item_ptr])
         include = val[item_ptr] + next_fillbag
      exclude = fill_bag(item_ptr+1, total_weight)
      max_value = max(include, exclude)
      memoize_cache[item_ptr] = max_value
      return max_value
   return fill_bag( 0, 0 )

if __name__ == '__main__':
   testcases = [
      # ( [W, val, wt], expected_output )
      ( [ 4, [ 1, 2, 3 ], [ 4, 5, 1 ] ], 3 ),                  # Original case
      ( [ 3, [ 1, 2, 3 ], [ 4, 5, 6 ] ], 0 ),                  # All items exceed W
      ( [ 5, [ 10, 40, 30, 50 ], [ 5, 4, 6, 3 ] ], 50 ),       # GFG standard case
      ( [ 50, [ 60, 100, 120 ], [ 10, 20, 30 ] ], 220 ),       # Classic 2-item combo (20 + 30)
      ( [ 5, [ 10, 100, 1 ], [ 2, 4, 1 ] ], 101 ),             # Heavy high-value item after light item
      ( [ 7, [ 1, 4, 5, 7 ], [ 1, 3, 4, 5 ] ], 9 ),            # Pair (3 + 4) beats single item (5)
      ( [ 0, [ 10, 20 ], [ 1, 2 ] ], 0 ),                      # Zero capacity
      ( [ 10, [ 42 ], [ 10 ] ], 42 ),                          # Single item exact fit
   ]
   for num, testcase in enumerate(testcases,1):
      input, output = testcase
      w = input[0]
      val = input[1]
      wt = input[2]
      calculated = knapsack_bruteforce( w, val, wt )
      assert calculated == output, f"Testcase {num}: Expected {output}, received {calculated}"

      calculated = knapsack_memoize( w, val, wt )
      assert calculated == output, f"Testcase {num}: Expected {output}, received {calculated}"