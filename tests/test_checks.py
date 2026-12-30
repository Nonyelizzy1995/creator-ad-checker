from ad_checker.checks import check_ad

def test_clean_ad_passes(): assert check_ad("Bedwetting is not laziness","₦4,000","https://selar.com/x",1080,1350)==[]
def test_risky_claim_flagged(): assert any("Risky" in w for w in check_ad("Cure bedwetting in 3 days","","http://x",800,800))
