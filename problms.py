def is_pal(ans):
    n=len(ans)
    l=0
    r=n-1
    while l<n:
        if ans[l]!=ans[r]:
            return False
        l+=1
        r-=1
    return True
######
def is_repeat(s):
    d={}
    for i in s:
        if i in d:
            return False
        else:
            d[i]=1
    return True
######
def LongestSubstring(s):
    n=len(s)
    i=0
    ans=""
    while i<n:
        j=i
        string=""
        while j<n:
            string+=s[j]
            if is_repeat(string):
                if len(string)>len(ans):
                    ans=string
            j+=1


        i+=1
    return ans
######
def Longestalindrome(s):
    n=len(s)
    i=0
    ans=""
    while i<n:
        j=i
        string=""
        while j<n:
            string+=s[j]
            if is_pal(string):
                if len(string)>len(ans):
                    ans=string
            j+=1
        i+=1
    return ans