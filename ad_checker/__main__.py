import argparse
from .checks import check_ad

def main():
    p=argparse.ArgumentParser(description="Check a creator ad before publishing")
    p.add_argument("--headline",required=True); p.add_argument("--price",default=""); p.add_argument("--url",required=True)
    p.add_argument("--width",type=int,default=1080); p.add_argument("--height",type=int,default=1350)
    a=p.parse_args(); warnings=check_ad(a.headline,a.price,a.url,a.width,a.height)
    print("\n".join("- "+w for w in warnings) if warnings else "Looks ready. Still read it once on your phone before publishing.")

if __name__=="__main__": main()
