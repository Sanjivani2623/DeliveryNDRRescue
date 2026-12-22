"""Every customer-facing sentence lives here: (English, Hinglish)."""
T = {
    "open_CUSTOMER_NOT_REACHABLE": (
        "Hi, this is Dellivery for {brand}. We tried to deliver your order (AWB {awb}) but could not reach you. When should we try again?",
        "Namaste, {brand} ki taraf se Dellivery. Aapka order (AWB {awb}) deliver karne aaye the par aapse baat nahi ho payi. Dobara kab aayein?"),
    "open_FUTURE_DELIVERY_REQUESTED": (
        "Hi, this is Dellivery for {brand}. You asked for a later delivery of your order (AWB {awb}). Which day and time suit you?",
        "Namaste, {brand} ki taraf se Dellivery. Aapne order (AWB {awb}) baad mein mangwaya tha. Kaunsa din aur time theek hai?"),
    "open_ADDRESS_ISSUE": (
        "Hi, this is Dellivery for {brand}. We could not find your address for order AWB {awb}. Please send the full address with house number, landmark and pincode.",
        "Namaste, {brand} ki taraf se Dellivery. Order AWB {awb} ka address nahi mila. Ghar number, landmark aur pincode ke saath poora address bhejiye."),
    "open_CUSTOMER_REFUSED": (
        "Hi, this is Dellivery for {brand}. Our courier noted that order AWB {awb} was refused. Do you still want it? If yes, tell us a day and time.",
        "Namaste, {brand} ki taraf se Dellivery. Courier ke hisaab se order AWB {awb} refuse hua. Kya aapko ab bhi chahiye? Chahiye to din aur time batayein."),
    "open_COD_NOT_READY": (
        "Hi, this is Dellivery for {brand}. Cash was not ready for order AWB {awb}. You can pay online, or choose another delivery day and time.",
        "Namaste, {brand} ki taraf se Dellivery. Order AWB {awb} ke liye cash ready nahi tha. Online pay kar sakte hain, ya delivery ka naya din aur time batayein."),
    "stop_hint": ("Reply STOP to opt out.", "Messages band karne ke liye STOP likhein."),
    "ask_day": ("Which day? Any day up to {last}, not Sunday.", "Kaunsa din? {last} tak koi bhi din, Sunday nahi."),
    "ask_slot": ("Which time: morning, afternoon or evening?", "Kaunsa time: subah, dopahar ya shaam?"),
    "bad_day": ("We can deliver only from today to {last}, not on Sunday. Which day and time?",
                "Delivery sirf aaj se {last} tak ho sakti hai, Sunday nahi. Kaunsa din aur time?"),
    "confirm_reattempt": ("Please confirm: deliver again on {date}, {slot}. Reply Yes or No.",
                          "Confirm karein: {date}, {slot} ko dobara delivery. Haan ya Nahi likhein."),
    "confirm_address": ("Please confirm the new address: {address}. Reply Yes or No.",
                        "Naya address confirm karein: {address}. Haan ya Nahi likhein."),
    "confirm_prepaid": ("Please confirm: switch this order to online payment? Reply Yes or No.",
                        "Confirm karein: is order ko online payment mein badlein? Haan ya Nahi likhein."),
    "confirm_rto": ("Please confirm: cancel delivery and return this order? Reply Yes or No.",
                    "Confirm karein: delivery cancel karke order wapas bhej dein? Haan ya Nahi likhein."),
    "done_reattempt": ("Done. Your re-attempt is booked for {date}, {slot}.", "Ho gaya. {date}, {slot} ko delivery book ho gayi hai."),
    "done_address": ("Done. Your address is updated.", "Ho gaya. Aapka address update ho gaya hai."),
    "done_prepaid": ("Done. Your order is now prepaid and a payment link is on its way.", "Ho gaya. Order prepaid ho gaya hai, payment link aa raha hai."),
    "done_rto": ("Done. This order will be returned. You will not have to pay for it on delivery.",
                 "Ho gaya. Yeh order wapas jayega. Delivery par kuch pay nahi karna hoga."),
    "ask_address": ("Please send the full address with house number, landmark and pincode.",
                    "Ghar number, landmark aur pincode ke saath poora address bhejiye."),
    "ask_line": ("Please send the house number and street.", "Ghar number aur gali/sadak batayein."),
    "ask_pin": ("Please send the 6 digit pincode.", "6 digit ka pincode bhejiye."),
    "bad_pin": ("We cannot deliver to pincode {pin}. Please check and send the correct pincode.",
                "Pincode {pin} par delivery nahi ho sakti. Sahi pincode bhejiye."),
    "ask_landmark": ("Any nearby landmark? Reply 'no' if none.", "Paas ka koi landmark? Nahi hai to 'nahi' likhein."),
    "change": ("Okay, nothing changed. What would you like instead?", "Theek hai, kuch nahi badla. Aap kya chahte hain?"),
    "no_promise": ("We cannot offer discounts or refunds here. We can deliver on another day or return the order. What would you like?",
                   "Hum yahan discount ya refund nahi de sakte. Delivery kisi aur din ho sakti hai ya order wapas ja sakta hai. Aap kya chahenge?"),
    "close": ("Sorry for the trouble. We will not push further. Our support team can help if you need anything.",
              "Takleef ke liye maafi. Hum aur pareshan nahi karenge. Zaroorat ho to hamari support team madad karegi."),
    "redirect": ("I can only help with this delivery. When should we deliver, or what should we change?",
                 "Main sirf is delivery mein madad kar sakta hoon. Kab deliver karein, ya kya badalna hai?"),
    "handoff": ("Our team will check this and contact you.", "Hamari team ise check karke aapse contact karegi."),
    "unknown": ("We could not confirm that change yet. Our team will check it and contact you.",
                "Yeh change abhi confirm nahi ho paya. Hamari team check karke contact karegi."),
    "conflict": ("A different request is already recorded for this order. Our team will contact you.",
                 "Is order ke liye pehle se ek alag request darj hai. Hamari team contact karegi."),
    "already": ("Your request is already recorded.", "Aapki request pehle hi darj ho chuki hai."),
    "opted_out": ("You are opted out. We will not message you again.", "Aapko opt out kar diya gaya hai. Ab koi message nahi aayega."),
}
SLOT_HI = {"morning": "subah", "afternoon": "dopahar", "evening": "shaam"}


def say(key, lang, **values):
    return T[key][1 if lang == "hinglish" else 0].format(**values)
