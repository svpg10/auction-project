def auctionwinner(biddingdata) :
    hbid =0
    winner =""
    for bidder in biddingdata :
    
        biddingprice = biddingdata[bidder]
        if biddingprice>hbid :
            hbid=biddingprice
            winner =bidder
    print(f"bidding winner is {winner} their bid is {hbid}")

alphaauction = {}
over = False
while not over :
   name = input("enter the name :")
   amount = int (input("enter the bidding amount :"))
   alphaauction[name]=amount
   k=input(' there are someone to bid (y/n) :')
   if k== "n" :
      over = True
auctionwinner(alphaauction)