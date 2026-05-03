C = "あかがさざただなはばぱまやゃらわ"
L = "いきぎしじちぢにひびみりを"
U = "うくぐすずつづっぬふぶむゆゅるん"
R = "えけげせぜてでねへべめれ"
D = "おこごそぞとどのほぼもよょろー"

def flick_pattern(st:string) -> string:
    ret = ""
    for char in st:
        if char  in C: ret += "C"; continue 
        if char  in L: ret += "L"; continue
        if char  in U: ret += "U"; continue
        if char  in R: ret += "R"; continue
        if char  in D: ret += "D"; continue
        return ""
        
    return ret

def vow2flick(st: string) -> string:
    ret = ""
    for char in st:
        if char == 'A': ret += "C"; continue
        if char == 'E': ret += "R"; continue
        if char == 'I': ret += "L"; continue
        if char == 'O': ret += "D"; continue
        if char == 'U': ret += "U"; continue
    return ret

