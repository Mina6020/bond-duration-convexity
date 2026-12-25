def price(y, coupon=.04, years=5, face=100):
    if y <= -1 or years < 1 or face <= 0:
        raise ValueError("Invalid inputs")
    return sum(face*coupon/(1+y)**t for t in range(1,years+1))+face/(1+y)**years

def scenarios():
    base=price(.05)
    return [100*(price(.05+d)/base-1) for d in [-.02,-.01,0,.01,.02]]

def approximations(y=.05, coupon=.04, years=5, step=.0001):
    p=price(y,coupon,years)
    down,up=price(y-step,coupon,years),price(y+step,coupon,years)
    duration=(down-up)/(2*step*p)
    convexity=(down+up-2*p)/(step*step*p)
    return [(d, -duration*d, -duration*d+.5*convexity*d*d) for d in [-.02,-.01,0,.01,.02]]

if __name__ == "__main__":
    print(scenarios())
