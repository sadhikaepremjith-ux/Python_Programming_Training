def rotate(matrix):
    n=len(matrix)
    
    #step 1: take transpose
    for i in range(n):
        for j in range(i+1,n):
            # a,b=b,a
            matrix[i][j],matrix[j][i]=matrix[j][i],matrix[i][j]
            
    for row in matrix:
        row.reverse()
        
#main
matrix=[
    [1,2,3],
    [4,5,6],
    [7,8,9]
]
rotate(matrix)
for i in matrix:
    print(i)