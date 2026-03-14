ovqtlar = {
            "shorva"    :   30000,
            "palov"     :   35000,
            "somsa"     :   8000,
            "lavash"    :   32000,
            "pelmen"    :   18000,
        }
ichimlik = {
            "cola_0.5"      :   8000,
            "fanta"         :   15000,
            "pepsi"         :   14000,
            "suv"           :   3000,
            "redbul"        :   18000,
            "cola_1.5"      :   16000
}
shirinliklar = {
            "alpengold"      :   15000,
            "sinigrs"        :   10000,
            "bounty"          :   14000,
            "milka"            :   3000,
            "kitkat"         :   18000
}

menyu = """
    Oshxonamizga xush kelipsiz!
    
    1) Ovqtlar
    2) Ichimlik
    3) Shirinliklar
    0) Chiqish
"""
while True:
    print(menyu)
    menyu_tanla = int(input(f"\n\tMenyularni birini tanlang: "))
    if menyu_tanla == 0:
        print("tashrifingiz uchun rahmat!")
        break
    elif menyu_tanla == 1:
        print(f"\n\tshorva    ->   {ovqtlar["shorva"]}")
        print(f"\tpalov       ->   {ovqtlar["palov"]}")
        print(f"\tsomsa       ->   {ovqtlar["somsa"]}")
        print(f"\tlavash      ->   {ovqtlar["lavash"]}")
        print(f"\tpelmen      ->   {ovqtlar["pelmen"]}")
    elif menyu_tanla == 2:
        print(f"\n\tcola 0.5    ->   {ichimlik["cola_0.5"]}")
        print(f"\tfanta         ->   {ichimlik["fanta"]}")
        print(f"\tpepsi         ->   {ichimlik["pepsi"]}")
        print(f"\tsuv           ->   {ichimlik["suv"]}")
        print(f"\tredbul        ->   {ichimlik["redbul"]}")
        print(f"\tcola 1.5     ->    {ichimlik["cola_1.5"]}")
    elif menyu_tanla == 3:
        print(f"\n\talpengold     ->   {shirinliklar["alpengold"]}")
        print(f"\tsinickirs       ->   {shirinliklar["sinigrs"]}")
        print(f"\tbounty          ->   {shirinliklar["bounty"]}")
        print(f"\tmilka           ->   {shirinliklar["milka"]}")
        print(f"\tkit-kat         ->   {shirinliklar["kitkat"]}")
    else:
        print("\n\tBunday menyu yoq!")