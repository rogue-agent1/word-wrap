#!/usr/bin/env python3
"""word_wrap - Text wrapping utility."""
import sys,argparse,json,textwrap
def main():
    p=argparse.ArgumentParser(description="Word wrapper")
    p.add_argument("text",help="Text or @filename")
    p.add_argument("-w","--width",type=int,default=80)
    p.add_argument("--indent",default="")
    p.add_argument("--json",action="store_true")
    args=p.parse_args()
    text=args.text
    if text.startswith("@"):
        with open(text[1:]) as f:text=f.read()
    wrapped=textwrap.fill(text,width=args.width,initial_indent=args.indent,subsequent_indent=args.indent)
    if args.json:print(json.dumps({"original_length":len(text),"wrapped_length":len(wrapped),"lines":wrapped.count("\n")+1,"width":args.width}))
    else:print(wrapped)
if __name__=="__main__":main()
