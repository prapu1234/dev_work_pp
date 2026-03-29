N=int(input())
input_list=map(str,input().split())
op_list=[]
for items in input_list:
    if items==items[::-1]:
        op_list.append('True')
    else:
        op_list.append('False')
if all(x=='True' for x in op_list):
    print('True')
else:
    print('False')