# for this problem we need 4 pointers:
#top,left,bottom,right

#top is first row,left is first column,right is last row

def spiralOrder(matrix,m,n):
    top=0
    left=0
    bottom=m-1
    right=n-1
    while top<=bottom and left<=right:
        #first row
        for i in range(left,right+1):
            print(matrix[top][i],end=" ")
        top+=1
        #right column
        for i in range(top,bottom+1):
            print(matrix[i][right],end=" ")
            #6 9 done
        right=right-1
        #8 7
        #bottom row
        if top<=bottom:
            for i in range(right,left-1,-1):
                print(matrix[i][left],end=" ")
            
        bottom=bottom-1
        #print 4 and 5
        if left<=right:
            for i in range(bottom,top-1,-1):
                print(matrix[i][left],end=" ")
                
            left=left+1           

#main
matrix=[[1,2,3],[4,5,6],[7,8,9]]
print(spiralOrder(matrix,3,3))