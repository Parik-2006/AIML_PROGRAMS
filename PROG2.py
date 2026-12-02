# ALPHA BETA PRUNING ALGORITHM
pruned = []

def minimax(arr, start, end, depth, index, alpha, beta, maximizing, current_depth):
    if(depth == 0):
        return arr[start]
    mid = (start + end) // 2
    if maximizing:
        best = float('-inf')
        left = minimax(arr, start, mid, depth-1, 2*index+1, alpha, beta, False, current_depth+1)
        best = max(best, left)
        alpha = max(alpha, best)

        if(beta <= alpha):
            pruned.append([2*index+2, current_depth+1])
            return best
        right = minimax(arr, mid+1, end, depth-1, 2*index+2, alpha, beta, False, current_depth+1)
        best = max(best, right)
        return best
    else:
        best = float('inf')
        left = minimax(arr, start, mid, depth-1, 2*index+1, alpha, beta, True, current_depth+1)
        best = min(best, left)
        beta = min(beta, best)

        if(beta <= alpha):
            pruned.append([2*index+2, current_depth+1])
            return best
        right = minimax(arr, mid+1, end, depth-1, 2*index+2, alpha, beta, True, current_depth+1)
        best = min(best, right)
        return best

arr = list(map(int, input("Enter the Flattened Game Tree:").split()))
depth = int(input("Enter the depth of the Tree:"))
if(len(arr) != 2**depth):
    print("Invalid number of Leaf Nodes..")
else:
    result = minimax(arr, 0, len(arr)-1, depth, 0, float('-inf'), float('inf'), True, 0)
    print("Evaluated Result:", result)
    print("Pruned Nodes:", pruned)
        
    