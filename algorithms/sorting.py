def bubble_sort(values):
    result=list(values)
    for i in range(len(result)-1):
        changed=False
        for j in range(len(result)-1-i):
            if result[j]>result[j+1]:
                result[j],result[j+1]=result[j+1],result[j]
                changed=True
        if not changed: break
    return result
